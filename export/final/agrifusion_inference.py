"""AgriFusion Sentinel — standalone inference (Streamlit-ready)."""
import json
from pathlib import Path
import numpy as np
import torch
from PIL import Image, ImageOps
from torchvision import transforms as T
from agrifusion_model import AgriFusionNet, GradCAM

class AgriFusionPredictor:
    def __init__(self, export_dir, device=None, low_conf_threshold=0.5):
        d = Path(export_dir)
        self.meta = json.loads((d / "model_meta.json").read_text())
        self.pre = json.loads((d / "preprocess_config.json").read_text())
        self.T = json.loads((d / "calibration.json").read_text()).get("temperature", 1.0)
        self.device = torch.device(device or ("cuda" if torch.cuda.is_available() else "cpu"))
        self.disease_classes = self.meta["disease_classes"]; self.crop_classes = self.meta.get("crop_classes")
        self.model = AgriFusionNet(self.meta["backbone"], len(self.disease_classes),
                                   len(self.crop_classes) if self.crop_classes else None,
                                   self.meta["embed_dim"], self.meta["dropout"], pretrained=False)
        self.model.load_state_dict(torch.load(d / "model_weights.pt", map_location=self.device, weights_only=True))
        self.model.to(self.device).eval()
        self.tf = T.Compose([T.Resize(self.pre["eval_resize"]), T.CenterCrop(self.pre["input_size"]), T.ToTensor(),
                             T.Normalize(self.pre["mean"], self.pre["std"])])
        self.crop_valid = self.meta.get("crop_trained_idx") or None
        self.low_conf = low_conf_threshold

    @staticmethod
    def _to_rgb(image):
        im = Image.open(image) if not isinstance(image, Image.Image) else image
        return ImageOps.exif_transpose(im).convert("RGB")

    def predict(self, image, topk=3, with_cam=False):
        img = self._to_rgb(image)
        x = self.tf(img).unsqueeze(0).to(self.device)
        with torch.no_grad():
            out = self.model(x)
        p = torch.softmax(out["disease"].float() / self.T, 1)[0].cpu().numpy()
        order = np.argsort(-p)[:topk]
        ent = float(-(p * np.log(np.clip(p, 1e-12, 1))).sum())
        res = {"disease_topk": [{"class": self.disease_classes[i], "prob": float(p[i])} for i in order],
               "confidence": float(p[order[0]]), "entropy": ent,
               "low_confidence": bool(p[order[0]] < self.low_conf), "temperature": self.T}
        if "crop" in out:
            lc = out["crop"].float()[0].cpu().numpy()
            if self.crop_valid:
                mask = np.full_like(lc, -1e9); mask[self.crop_valid] = 0; lc = lc + mask
            pc = np.exp(lc - lc.max()); pc /= pc.sum(); j = int(pc.argmax())
            res["crop"] = {"class": self.crop_classes[j], "prob": float(pc[j])}
        if with_cam:
            cam = GradCAM(self.model); heat, _, _ = cam(x); cam.remove()
            res["gradcam"] = heat[0].cpu().numpy()
            res["input_image"] = np.asarray(img.resize((self.pre["input_size"], self.pre["input_size"])))
        return res
