"""AgriFusion Sentinel — model definitions (shared by training, Grad-CAM, export and the Streamlit app)."""
import warnings
import torch
import torch.nn as nn
import torch.nn.functional as F
from torchvision import models as tvm

BACKBONES = {
    "mobilenet_v3_large": ("mobilenet_v3_large", "MobileNet_V3_Large_Weights"),
    "mobilenet_v3_small": ("mobilenet_v3_small", "MobileNet_V3_Small_Weights"),
    "efficientnet_b0":    ("efficientnet_b0",    "EfficientNet_B0_Weights"),
}

def build_backbone(name, pretrained=True):
    fn_name, w_name = BACKBONES[name]
    fn = getattr(tvm, fn_name)
    status = "random_init"
    if pretrained:
        try:
            w = getattr(tvm, w_name).DEFAULT
            m = fn(weights=w); status = f"imagenet:{w}"
        except Exception as e:                                   # offline / blocked download
            warnings.warn(f"Pretrained weights for {name} unavailable ({type(e).__name__}); using random init.")
            m = fn(weights=None); status = f"random_init (pretrained failed: {type(e).__name__})"
    else:
        m = fn(weights=None)
    features = m.features
    was = features.training; features.eval()
    with torch.no_grad():
        c = features(torch.zeros(1, 3, 64, 64)).shape[1]
    features.train(was)
    return features, c, status

class ContextEncoder(nn.Module):
    """Encodes verified structured context: standardised numeric features + categorical embeddings."""
    def __init__(self, n_numeric=0, cat_cardinalities=(), out_dim=64, emb_dim=8, dropout=0.1):
        super().__init__()
        self.embs = nn.ModuleList([nn.Embedding(c + 1, emb_dim) for c in cat_cardinalities])   # +1 = unknown
        in_dim = n_numeric + emb_dim * len(cat_cardinalities)
        self.mlp = nn.Sequential(nn.Linear(in_dim, out_dim), nn.LayerNorm(out_dim), nn.Hardswish(), nn.Dropout(dropout))
        self.out_dim = out_dim
    def forward(self, numeric=None, categorical=None):
        parts = [] if numeric is None else [numeric]
        if categorical is not None:
            parts += [e(categorical[:, i]) for i, e in enumerate(self.embs)]
        return self.mlp(torch.cat(parts, 1))

class ConcatFusion(nn.Module):
    """Baseline fusion: concatenate image embedding and context embedding, project back."""
    def __init__(self, embed_dim, ctx_encoder):
        super().__init__()
        self.enc = ctx_encoder
        self.out = nn.Sequential(nn.Linear(embed_dim + ctx_encoder.out_dim, embed_dim), nn.LayerNorm(embed_dim), nn.Hardswish())
    def forward(self, z, ctx):
        return self.out(torch.cat([z, self.enc(**ctx)], 1))

class GatedContextFusion(nn.Module):
    """ContextFusion: FiLM modulation of the image embedding by context, mixed through a learned gate.
    out = g ⊙ (z ⊙ (1+γ(c)) + β(c)) + (1−g) ⊙ z,  g = σ(W[z; c]).  With g→0 it reduces to the image-only model."""
    def __init__(self, embed_dim, ctx_encoder):
        super().__init__()
        self.enc = ctx_encoder; d = ctx_encoder.out_dim
        self.gamma = nn.Linear(d, embed_dim); self.beta = nn.Linear(d, embed_dim)
        self.gate = nn.Linear(embed_dim + d, embed_dim)
        nn.init.zeros_(self.gamma.weight); nn.init.zeros_(self.gamma.bias); nn.init.zeros_(self.beta.weight); nn.init.zeros_(self.beta.bias)
    def forward(self, z, ctx):
        c = self.enc(**ctx)
        g = torch.sigmoid(self.gate(torch.cat([z, c], 1)))
        return g * (z * (1 + self.gamma(c)) + self.beta(c)) + (1 - g) * z

class AgriFusionNet(nn.Module):
    def __init__(self, backbone="mobilenet_v3_large", n_disease=None, n_crop=None, embed_dim=256,
                 dropout=0.2, pretrained=True, fusion=None):
        super().__init__()
        self.backbone_name = backbone
        self.features, c, self.weights_status = build_backbone(backbone, pretrained)
        self.pool = nn.AdaptiveAvgPool2d(1)
        self.proj = nn.Sequential(nn.Linear(c, embed_dim), nn.LayerNorm(embed_dim), nn.Hardswish(), nn.Dropout(dropout))
        self.fusion = fusion
        self.disease_head = nn.Linear(embed_dim, n_disease) if n_disease else None
        self.crop_head = nn.Linear(embed_dim, n_crop) if n_crop else None
        self.feat_channels = c
        self._frozen_prefix = 0

    def embed(self, x, context=None):
        z = self.proj(self.pool(self.features(x)).flatten(1))
        if self.fusion is not None:
            if context is None:
                raise ValueError("This model was built with ContextFusion and needs a context input.")
            z = self.fusion(z, context)
        return z

    def forward(self, x, context=None):
        z = self.embed(x, context)
        out = {"embedding": z}
        if self.disease_head is not None: out["disease"] = self.disease_head(z)
        if self.crop_head is not None: out["crop"] = self.crop_head(z)
        return out

    # ---- freezing helpers (frozen blocks keep BatchNorm in eval mode) ----
    def freeze_backbone(self):
        for p in self.features.parameters(): p.requires_grad = False
        self._frozen_prefix = len(self.features)

    def unfreeze_last(self, n_blocks):
        n_blocks = max(0, min(n_blocks, len(self.features)))
        for p in self.features.parameters(): p.requires_grad = False
        for block in list(self.features)[len(self.features) - n_blocks:]:
            for p in block.parameters(): p.requires_grad = True
        self._frozen_prefix = len(self.features) - n_blocks

    def unfreeze_all(self):
        for p in self.parameters(): p.requires_grad = True
        self._frozen_prefix = 0

    def train(self, mode=True):
        super().train(mode)
        if mode:
            for i, block in enumerate(self.features):
                if i < self._frozen_prefix: block.eval()
        return self

    def gradcam_layer(self):
        return self.features[-1]

class GradCAM:
    """Grad-CAM (Selvaraju et al., 2017) on a convolutional layer. Works with frozen backbones
    because the input tensor is made to require grad."""
    def __init__(self, model, target_layer=None, head="disease"):
        self.model, self.head = model, head
        self.layer = target_layer if target_layer is not None else model.gradcam_layer()
        self.acts = self.grads = None
        self._h = self.layer.register_forward_hook(self._fwd)

    def _fwd(self, module, inp, out):
        self.acts = out
        if out.requires_grad:
            out.register_hook(self._bwd)

    def _bwd(self, grad):
        self.grads = grad

    def __call__(self, x, class_idx=None, context=None):
        was_training = self.model.training
        self.model.eval()
        x = x.detach().clone().requires_grad_(True)
        with torch.enable_grad():
            logits = self.model(x, context)[self.head].float()
            probs = logits.softmax(1)
            idx = logits.argmax(1) if class_idx is None else torch.as_tensor(class_idx, device=x.device).view(-1)
            self.model.zero_grad(set_to_none=True)
            logits.gather(1, idx.view(-1, 1)).sum().backward()
        w = self.grads.float().mean(dim=(2, 3), keepdim=True)
        cam = F.relu((w * self.acts.float()).sum(1, keepdim=True))
        cam = F.interpolate(cam, size=x.shape[-2:], mode="bilinear", align_corners=False).squeeze(1)
        flat = cam.flatten(1)
        mn, mx = flat.min(1, keepdim=True)[0], flat.max(1, keepdim=True)[0]
        cam = ((flat - mn) / (mx - mn + 1e-8)).view_as(cam)
        self.model.train(was_training)
        return cam.detach(), idx.detach(), probs.detach()

    def remove(self):
        self._h.remove()
