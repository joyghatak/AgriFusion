"""
AgriFusion Sentinel — Predictor Service.
Wraps model loading, inference execution, Grad-CAM generation,
and confidence calibration with high-performance caching.
"""

import sys
import os
import json
from pathlib import Path
from typing import Dict, Any, List, Tuple
import numpy as np
import torch
from PIL import Image, ImageOps
import matplotlib
import matplotlib.cm as cm
import streamlit as st

# Ensure export/final is on path so agrifusion_inference and agrifusion_model can be imported
EXPORT_DIR = Path(__file__).resolve().parent.parent / "export" / "final"
if str(EXPORT_DIR) not in sys.path:
    sys.path.insert(0, str(EXPORT_DIR))

from agrifusion_inference import AgriFusionPredictor


@st.cache_resource(show_spinner="Loading AgriFusion Sentinel model weights & calibrator...")
def get_cached_predictor(model_dir: str = None) -> AgriFusionPredictor:
    """Load model once and keep in memory across Streamlit reruns."""
    path = model_dir or str(EXPORT_DIR)
    predictor = AgriFusionPredictor(path)
    return predictor


def check_plant_presence(image: Image.Image, min_coverage: float = 0.08) -> Dict[str, Any]:
    """
    Evaluates whether the input image contains recognizable crop foliage or plant tissue
    using HSV color-space vegetation indices.
    Returns boolean status and vegetation coverage percentage.
    """
    from matplotlib.colors import rgb_to_hsv
    im = image.convert("RGB").resize((160, 160))
    arr = np.array(im).astype(float) / 255.0
    hsv = rgb_to_hsv(arr)
    h = hsv[:, :, 0] * 360.0  # Hue 0..360
    s = hsv[:, :, 1]          # Saturation 0..1
    v = hsv[:, :, 2]          # Value 0..1

    # Active vegetation: Yellow-green to deep green (Hue 35° to 170°) with minimum saturation
    green_mask = (h >= 35) & (h <= 170) & (s >= 0.12) & (v >= 0.10)

    # Diseased brown / necrotic leaf tissue: Hue 25° to 35° with medium saturation
    necrotic_mask = (h >= 25) & (h < 35) & (s >= 0.18) & (s <= 0.70) & (v >= 0.12) & (v <= 0.75)

    plant_mask = green_mask | necrotic_mask
    coverage = float(np.mean(plant_mask))
    is_plant = coverage >= min_coverage

    return {
        "is_plant": is_plant,
        "coverage": coverage,
        "green_ratio": float(np.mean(green_mask)),
        "necrotic_ratio": float(np.mean(necrotic_mask))
    }


def evaluate_triage_status(confidence: float, entropy: float, low_conf_threshold: float = 0.50) -> Dict[str, Any]:
    """
    Computes a risk-coverage triage category for clinical field decision support:
    - High Confidence (Green): Conclusive diagnosis, proceed with recommended treatments.
    - Moderate Confidence (Amber): Intermediate confidence, confirm with secondary symptoms.
    - Low Confidence / OOD Guard (Red): Suspicion of Out-Of-Distribution (unseen species/disease).
    """
    if confidence < low_conf_threshold or entropy > 2.2:
        return {
            "status": "OOD_WARNING",
            "badge": "🚨 Low Confidence / Out-of-Distribution Warning",
            "color": "#ef4444",
            "bg_color": "rgba(239, 68, 68, 0.12)",
            "border_color": "#ef4444",
            "recommendation": "The model confidence is below the reliability threshold or entropy is high. The leaf may belong to an uncataloged crop, a non-plant subject, or exhibit atypical compound damage. Physical inspection or laboratory testing recommended.",
            "is_reliable": False
        }
    elif confidence < 0.82 or entropy > 1.2:
        return {
            "status": "MODERATE_CONFIDENCE",
            "badge": "⚠️ Moderate Confidence — Secondary Confirmation Advised",
            "color": "#f59e0b",
            "bg_color": "rgba(245, 158, 11, 0.12)",
            "border_color": "#f59e0b",
            "recommendation": "Diagnosis is probable but exhibits moderate ambiguity. Check for early-stage symptoms, adjacent crop status, or cross-reference the top-3 differential diagnosis.",
            "is_reliable": True
        }
    else:
        return {
            "status": "HIGH_CONFIDENCE",
            "badge": "✅ Conclusive Diagnosis — High Calibrated Confidence",
            "color": "#10b981",
            "bg_color": "rgba(16, 185, 129, 0.12)",
            "border_color": "#10b981",
            "recommendation": "High confidence with low predictive entropy. Proceed with targeted agronomic containment, cultural remediation, or preventive treatment as specified.",
            "is_reliable": True
        }


def create_cam_overlay(
    input_image_np: np.ndarray,
    cam_heatmap: np.ndarray,
    colormap_name: str = "jet",
    alpha: float = 0.45,
    threshold: float = 0.0
) -> np.ndarray:
    """
    Blends the 2D Grad-CAM heatmap with the original RGB image.
    cam_heatmap is normalized in [0, 1].
    threshold filters out lower background heat for crisp focus.
    """
    norm_cam = np.clip(cam_heatmap, 0.0, 1.0)
    if threshold > 0.0:
        norm_cam = np.where(norm_cam >= threshold, norm_cam, 0.0)
        # renormalize remaining
        if norm_cam.max() > 0:
            norm_cam = norm_cam / norm_cam.max()

    # Get colormap (compatible with matplotlib >=3.7 and older)
    try:
        cmap = matplotlib.colormaps[colormap_name]
    except Exception:
        try:
            cmap = cm.get_cmap(colormap_name)
        except Exception:
            cmap = matplotlib.colormaps["jet"]
    colored_cam = cmap(norm_cam)[:, :, :3]  # drop alpha channel -> float [0, 1]
    colored_cam = (colored_cam * 255.0).astype(np.uint8)

    # Ensure input image is uint8 0..255
    if input_image_np.max() <= 1.0 and input_image_np.dtype != np.uint8:
        base_img = (input_image_np * 255.0).astype(np.uint8)
    else:
        base_img = input_image_np.astype(np.uint8)

    # Resize colored_cam if shapes don't match
    if colored_cam.shape[:2] != base_img.shape[:2]:
        cam_pil = Image.fromarray(colored_cam).resize((base_img.shape[1], base_img.shape[0]), Image.BILINEAR)
        colored_cam = np.array(cam_pil)

    # Blend
    blended = (base_img.astype(float) * (1.0 - alpha) + colored_cam.astype(float) * alpha).astype(np.uint8)
    return blended


def run_single_inference(
    predictor: AgriFusionPredictor,
    image: Image.Image,
    topk: int = 5,
    with_cam: bool = True,
    low_conf_threshold: float = 0.50
) -> Dict[str, Any]:
    """Execute complete diagnostic evaluation for a single image."""
    result = predictor.predict(image, topk=topk, with_cam=with_cam)
    triage = evaluate_triage_status(result["confidence"], result["entropy"], low_conf_threshold)
    result["triage"] = triage
    return result


def run_batch_inference(
    predictor: AgriFusionPredictor,
    images: List[Tuple[str, Image.Image]],
    topk: int = 3,
    low_conf_threshold: float = 0.50
) -> List[Dict[str, Any]]:
    """Execute batched inference over multiple images."""
    batch_results = []
    for filename, img in images:
        try:
            res = predictor.predict(img, topk=topk, with_cam=False)
            triage = evaluate_triage_status(res["confidence"], res["entropy"], low_conf_threshold)
            top1 = res["disease_topk"][0]
            batch_results.append({
                "filename": filename,
                "top_class": top1["class"],
                "confidence": top1["prob"],
                "entropy": res["entropy"],
                "status": triage["status"],
                "is_reliable": triage["is_reliable"],
                "temperature": res["temperature"],
                "error": None
            })
        except Exception as e:
            batch_results.append({
                "filename": filename,
                "top_class": "ERROR",
                "confidence": 0.0,
                "entropy": 0.0,
                "status": "ERROR",
                "is_reliable": False,
                "temperature": 1.0,
                "error": str(e)
            })
    return batch_results
