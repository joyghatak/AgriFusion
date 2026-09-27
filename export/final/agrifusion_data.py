"""AgriFusion Sentinel — data utilities (kept in a module so DataLoader workers can pickle them on Windows)."""
from pathlib import Path
import torch
from torch.utils.data import Dataset
from PIL import Image, ImageOps
from torchvision import transforms as T

IGNORE_INDEX = -100
IMAGENET_MEAN, IMAGENET_STD = [0.485, 0.456, 0.406], [0.229, 0.224, 0.225]

def load_rgb(path):
    """Open any image (L, P, RGBA, CMYK, 16-bit …), apply EXIF orientation, return 3-channel RGB."""
    with Image.open(path) as im:
        im = ImageOps.exif_transpose(im)
        if im.mode in ("I;16", "I;16B", "I"):
            im = im.point(lambda v: v * (1 / 256)).convert("L")
        return im.convert("RGB")

def build_transforms(img_size=224, eval_resize=256, train=True):
    if train:
        return T.Compose([
            T.RandomResizedCrop(img_size, scale=(0.6, 1.0), ratio=(3 / 4, 4 / 3)),
            T.RandomHorizontalFlip(),
            T.RandomRotation(15),
            T.ColorJitter(brightness=0.15, contrast=0.15, saturation=0.10, hue=0.0),  # hue fixed: colour is diagnostic
            T.ToTensor(),
            T.Normalize(IMAGENET_MEAN, IMAGENET_STD),
        ])
    return T.Compose([T.Resize(eval_resize), T.CenterCrop(img_size), T.ToTensor(),
                      T.Normalize(IMAGENET_MEAN, IMAGENET_STD)])

class ManifestDataset(Dataset):
    """Returns (image_tensor, disease_idx, crop_idx, row_id). Missing labels are IGNORE_INDEX (-100)."""
    def __init__(self, df, transform, path_col="image_path"):
        self.paths = df[path_col].astype(str).tolist()
        self.disease = df["disease_idx"].astype("int64").tolist()
        self.crop = df["crop_idx"].astype("int64").tolist()
        self.row_id = df["row_id"].astype("int64").tolist()
        self.transform = transform
    def __len__(self):
        return len(self.paths)
    def __getitem__(self, i):
        x = self.transform(load_rgb(self.paths[i]))
        return x, self.disease[i], self.crop[i], self.row_id[i]
