"""
AgriFusion Sentinel — Clinical Diagnostic Studio View.
Interactive leaf analysis with calibrated probability, Grad-CAM saliency studio,
dynamic agronomic treatment recommendations, and exportable reports.
"""

import os
import json
from pathlib import Path
from typing import Optional
from PIL import Image
import numpy as np
import streamlit as st
import pandas as pd

from services.predictor_service import (
    get_cached_predictor,
    run_single_inference,
    create_cam_overlay,
    check_plant_presence
)
from services.agronomy_knowledge import get_disease_info, format_label
from services.report_exporter import generate_html_report
from ui.components import (
    render_triage_banner,
    plot_confidence_gauge,
    plot_topk_distribution,
    render_agronomy_protocol
)

DEMO_DIR = Path(__file__).resolve().parent.parent / "demo_samples"


def load_demo_manifest():
    """Load pre-indexed demo samples for quick 1-click testing."""
    manifest_path = DEMO_DIR / "samples.json"
    if manifest_path.exists():
        try:
            return json.loads(manifest_path.read_text())
        except Exception:
            pass
    return []


def render_diagnose_view():
    st.markdown("## 🔍 Plant Disease Diagnostic Studio")
    st.caption("Upload a high-resolution leaf photograph or select a pre-verified dataset specimen for instant calibrated evaluation.")

    predictor = get_cached_predictor()

    # Input method selection
    input_mode = st.radio(
        "Select Input Source:",
        ["📁 Upload File", "✨ Verified Sample Gallery", "📷 Camera Capture"],
        horizontal=True
    )

    image_to_process: Optional[Image.Image] = None
    sample_name = "User-Upload"

    if input_mode == "📁 Upload File":
        uploaded_file = st.file_uploader(
            "Choose a crop leaf image (JPEG, PNG, WEBP)",
            type=["jpg", "jpeg", "png", "webp", "bmp"]
        )
        if uploaded_file is not None:
            try:
                image_to_process = Image.open(uploaded_file)
                sample_name = uploaded_file.name
            except Exception as e:
                st.error(f"Failed to read image: {e}")

    elif input_mode == "✨ Verified Sample Gallery":
        demo_items = load_demo_manifest()
        if demo_items:
            st.markdown("##### Select a specimen to evaluate:")
            cols = st.columns(min(len(demo_items), 5))
            for i, item in enumerate(demo_items):
                col = cols[i % len(cols)]
                with col:
                    img_path = DEMO_DIR / item["filename"]
                    if img_path.exists():
                        try:
                            thumb = Image.open(img_path)
                            st.image(thumb, use_container_width=True)
                            friendly = format_label(item["label"])
                            if st.button(f"Load {friendly.split('—')[0].strip()}", key=f"btn_{item['label']}", use_container_width=True):
                                st.session_state["selected_demo"] = item
                        except Exception:
                            pass

            if "selected_demo" in st.session_state:
                sel = st.session_state["selected_demo"]
                sel_path = DEMO_DIR / sel["filename"]
                if sel_path.exists():
                    image_to_process = Image.open(sel_path)
                    sample_name = sel["label"]
                    st.success(f"Loaded: **{format_label(sel['label'])}** ({sel['filename']})")
        else:
            st.info("Demo samples directory initializing...")

    elif input_mode == "📷 Camera Capture":
        cam_photo = st.camera_input("Capture leaf image")
        if cam_photo is not None:
            image_to_process = Image.open(cam_photo)
            sample_name = "Camera-Capture"

    if image_to_process is None:
        st.markdown(
            """
            <div class="agri-card" style="text-align: center; padding: 48px 24px; border: 2px dashed rgba(148,163,184,0.3);">
                <div style="font-size: 40px; margin-bottom: 12px;">🌿</div>
                <h4 style="margin: 0; color: #64748b;">No Image Loaded Yet</h4>
                <p style="color: #94a3b8; font-size: 14px; margin: 4px 0 0 0;">Upload a leaf photo or pick a sample from the gallery above to trigger diagnosis.</p>
            </div>
            """, unsafe_allow_html=True
        )
        return

    # Plant Foliage Pre-Validation Guard
    plant_check = check_plant_presence(image_to_process, min_coverage=0.08)
    if not plant_check["is_plant"]:
        st.markdown(
            f"""
            <div class="agri-card" style="border-left: 5px solid #ef4444; background: rgba(239, 68, 68, 0.08); padding: 18px 22px; margin-top: 14px;">
                <div style="display: flex; align-items: center; gap: 10px;">
                    <span style="font-size: 24px;">🚫</span>
                    <div>
                        <h4 style="margin: 0; color: #ef4444;">Non-Plant / Out-of-Distribution Input Detected</h4>
                        <div style="font-size: 13.5px; margin-top: 4px; line-height: 1.5;">
                            The uploaded image has <strong>{plant_check['coverage']*100:.1f}%</strong> recognizable foliage chromaticity (below the 8.0% minimum threshold).
                            The model is specialized strictly for crop leaves; evaluating human faces, indoor rooms, animals, or non-plant objects triggers invalid closed-set predictions.
                        </div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True
        )
        force_run = st.checkbox("⚠️ Bypass Guard and Force Diagnostic Anyway (e.g. for completely dried, desaturated, or dead specimen)", value=False)
        if not force_run:
            st.info("💡 To obtain an accurate diagnosis, please upload a genuine crop leaf photo or pick a verified specimen from the gallery above.")
            return
    else:
        st.markdown(
            f"""
            <div style="margin-top: 10px; margin-bottom: 8px;">
                <span class="chip" style="background: rgba(16, 185, 129, 0.15); color: #10b981; font-size: 12px; padding: 4px 10px;">
                    🌿 Foliage Verified ({plant_check['coverage']*100:.1f}% plant coverage detected)
                </span>
            </div>
            """, unsafe_allow_html=True
        )

    # Trigger diagnostic processing
    with st.spinner("Analyzing foliar pathology & calculating temperature-calibrated probabilities..."):
        try:
            results = run_single_inference(predictor, image_to_process, topk=5, with_cam=True)
        except Exception as e:
            st.error(f"Inference error encountered: {str(e)}")
            return

    top1 = results["disease_topk"][0]
    agronomy = get_disease_info(top1["class"])

    st.markdown("---")

    # Render Triage Banner
    render_triage_banner(results["triage"])

    # Two column overview: Image & Visual Explainability vs Confidence & Metrics
    col_vis, col_stats = st.columns([1.1, 1], gap="large")

    with col_vis:
        st.markdown("### 🔬 Visual Explainability (Grad-CAM)")
        st.caption("Highlights specific morphological regions and lesions driving model attention.")

        # Interactive Grad-CAM controls
        ctrl_col1, ctrl_col2, ctrl_col3 = st.columns(3)
        with ctrl_col1:
            view_mode = st.selectbox("Display Mode", ["Blended Overlay", "Side-by-Side", "Heatmap Only", "Original Only"])
        with ctrl_col2:
            cmap_choice = st.selectbox("Colormap", ["jet", "viridis", "inferno", "plasma", "magma"])
        with ctrl_col3:
            cam_alpha = st.slider("Heatmap Opacity", 0.1, 1.0, 0.45, 0.05)

        thresh = st.slider("Background Noise Suppression Threshold", 0.0, 0.8, 0.15, 0.05,
                           help="Suppresses low-activation background noise to reveal primary lesion focus.")

        input_np = results["input_image"]
        gradcam_np = results["gradcam"]
        blended_cam = create_cam_overlay(input_np, gradcam_np, colormap_name=cmap_choice, alpha=cam_alpha, threshold=thresh)

        if view_mode == "Blended Overlay":
            st.image(blended_cam, caption="Grad-CAM Attention Overlay", use_container_width=True)
        elif view_mode == "Side-by-Side":
            s1, s2 = st.columns(2)
            with s1:
                st.image(input_np, caption="Normalized Input", use_container_width=True)
            with s2:
                st.image(blended_cam, caption=f"Attribution ({cmap_choice})", use_container_width=True)
        elif view_mode == "Heatmap Only":
            st.image(create_cam_overlay(np.zeros_like(input_np), gradcam_np, colormap_name=cmap_choice, alpha=1.0, threshold=thresh),
                     caption="Pure Attention Heatmap", use_container_width=True)
        else:
            st.image(input_np, caption="Original Input Specimen", use_container_width=True)

        st.caption("ℹ️ **Scientific Note:** Grad-CAM displays convolutional gradient activations. It localizes regions influencing the prediction, but is not proof of etiology.")

    with col_stats:
        st.markdown(f"### 🎯 Diagnosis: **{agronomy.get('condition')}**")
        st.markdown(f"**Target Host:** `{agronomy.get('crop')}` &nbsp;|&nbsp; **Pathogen:** `{agronomy.get('pathogen_type')}`")

        # Telemetry Metrics
        m1, m2, m3 = st.columns(3)
        with m1:
            st.metric("Calibrated Prob", f"{top1['prob']*100:.1f}%")
        with m2:
            st.metric("Predictive Entropy", f"{results['entropy']:.3f} nats")
        with m3:
            st.metric("Temperature T", f"{results['temperature']:.3f}")

        # Plotly Confidence Gauge
        st.plotly_chart(plot_confidence_gauge(top1["prob"]), use_container_width=True)

        # Top-5 Differential Distribution
        st.markdown("##### Top-5 Differential Diagnoses:")
        st.plotly_chart(plot_topk_distribution(results["disease_topk"]), use_container_width=True)

    # Detailed Table & Agronomic Treatment Plan
    st.markdown("---")
    render_agronomy_protocol(agronomy)

    # Export & Download Center
    st.markdown("---")
    st.markdown("### 📤 Diagnostic Artifacts & Report Export")
    exp_col1, exp_col2, exp_col3 = st.columns([1, 1, 1])

    with exp_col1:
        html_doc = generate_html_report(results, agronomy, sample_name=sample_name)
        st.download_button(
            label="📄 Download Agronomy Report (HTML / PDF)",
            data=html_doc,
            file_name=f"agrifusion_report_{sample_name.replace(' ', '_')}.html",
            mime="text/html",
            use_container_width=True
        )

    with exp_col2:
        export_payload = {
            "specimen": sample_name,
            "condition": agronomy.get("condition"),
            "crop": agronomy.get("crop"),
            "pathogen": agronomy.get("pathogen_type"),
            "severity": agronomy.get("severity"),
            "confidence": top1["prob"],
            "entropy": results["entropy"],
            "temperature_scaled": results["temperature"],
            "triage_status": results["triage"]["status"],
            "topk": results["disease_topk"]
        }
        st.download_button(
            label="💾 Export JSON Telemetry Package",
            data=json.dumps(export_payload, indent=2),
            file_name=f"telemetry_{sample_name.replace(' ', '_')}.json",
            mime="application/json",
            use_container_width=True
        )

    with exp_col3:
        # Differential table CSV
        diff_df = pd.DataFrame(results["disease_topk"])
        diff_df["class_name"] = diff_df["class"].apply(format_label)
        st.download_button(
            label="📊 Download Differential CSV",
            data=diff_df.to_csv(index=False),
            file_name=f"differential_{sample_name.replace(' ', '_')}.csv",
            mime="text/csv",
            use_container_width=True
        )
