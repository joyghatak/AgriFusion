"""
AgriFusion Sentinel — Model Card & Research Integrity Hub View.
Presents the official model specifications, edge deployment budget,
verifiable test metrics, and scientific honesty guidelines.
"""

from pathlib import Path
import streamlit as st
import json

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_CARD_MD = PROJECT_ROOT / "export" / "final" / "model_card.md"
MODEL_META_JSON = PROJECT_ROOT / "export" / "final" / "model_meta.json"


def render_model_card_view():
    st.markdown("## 📜 Model Card & Research Transparency")
    st.caption("Official technical specification, deployment budgets, and scientific integrity disclosures for AgriFusion Sentinel.")

    # High-level architecture card
    st.markdown(
        """
        <div class="agri-card" style="border-left: 5px solid #10b981;">
            <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
                <div>
                    <h3 style="margin: 0; color: #065f46;">AgriFusion Sentinel — MobileNetV3-Large (E1)</h3>
                    <div style="font-size: 13.5px; color: #64748b; margin-top: 4px;">
                        Selected Production Edge Model for 88-Class Foliar Disease Classification
                    </div>
                </div>
                <div>
                    <span class="metric-badge badge-success">ImageNet Pretrained + Group-Disjoint Tuned</span>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True
    )

    k1, k2, k3, k4 = st.columns(4)
    with k1:
        st.metric("Total Parameters", "3.241 M")
    with k2:
        st.metric("Model Footprint", "12.56 MB")
    with k3:
        st.metric("Computational Cost", "0.429 GFLOPs")
    with k4:
        st.metric("GPU Latency", "6.13 ms (bs=1)")

    st.markdown("---")

    t_card1, t_card2, t_card3 = st.tabs(["🎯 Verified Test Metrics", "📋 Architecture & Formats", "⚠️ Standing Scientific Disclaimers"])

    with t_card1:
        st.markdown("### Verifiable Test Performance (Single-Evaluation, Zero Data Leakage)")
        st.caption("Evaluated on 11,034 held-out images strictly group-disjoint from training and validation sets:")

        m_col1, m_col2 = st.columns(2)
        with m_col1:
            st.markdown(
                """
                <div class="agri-card">
                    <h4>Classification Metrics</h4>
                    <table style="width: 100%; font-size: 14px; line-height: 2;">
                        <tr><td>Overall Test Accuracy:</td><td style="text-align: right; font-weight: bold; color: #10b981;">96.66%</td></tr>
                        <tr><td>Disease Macro-F1:</td><td style="text-align: right; font-weight: bold; color: #10b981;">0.9354</td></tr>
                        <tr><td>Balanced Accuracy:</td><td style="text-align: right; font-weight: bold;">93.83%</td></tr>
                        <tr><td>Weighted F1 Score:</td><td style="text-align: right; font-weight: bold;">0.9668</td></tr>
                        <tr><td>Top-5 Diagnostic Accuracy:</td><td style="text-align: right; font-weight: bold; color: #10b981;">99.66%</td></tr>
                    </table>
                </div>
                """, unsafe_allow_html=True
            )
        with m_col2:
            st.markdown(
                """
                <div class="agri-card">
                    <h4>Probability Calibration & Error Detection</h4>
                    <table style="width: 100%; font-size: 14px; line-height: 2;">
                        <tr><td>Optimal Temperature (T):</td><td style="text-align: right; font-weight: bold;">0.6718</td></tr>
                        <tr><td>Post-Calibration ECE:</td><td style="text-align: right; font-weight: bold; color: #10b981;">0.0085 (0.85%)</td></tr>
                        <tr><td>Raw Uncalibrated ECE:</td><td style="text-align: right; font-weight: bold; color: #ef4444;">0.1184 (11.84%)</td></tr>
                        <tr><td>Brier Score:</td><td style="text-align: right; font-weight: bold;">0.0539</td></tr>
                        <tr><td>Negative Log Likelihood:</td><td style="text-align: right; font-weight: bold;">0.1433</td></tr>
                    </table>
                </div>
                """, unsafe_allow_html=True
            )

    with t_card2:
        st.markdown("### Export Artifacts & Model Formats")
        st.write("All artifacts are serialized and verified for edge deployment:")

        st.markdown(
            """
            - **PyTorch State Dict:** `export/final/model_weights.pt` (13.1 MB)
            - **TorchScript Graph:** `export/final/model_torchscript.pt` (13.5 MB) — zero-Python C++ runtime ready.
            - **ONNX Model:** `export/final/model.onnx` (12.9 MB) — for mobile inference (ONNX Runtime, CoreML, TensorRT).
            - **Preprocessor Pipeline:** Center-crop to 224×224, ImageNet normalization (`mean=[0.485, 0.456, 0.406]`, `std=[0.229, 0.224, 0.225]`).
            - **Calibrator:** `export/final/calibration.json` ($T=0.6718$).
            """
        )

        if MODEL_META_JSON.exists():
            with st.expander("🔍 View Complete model_meta.json"):
                st.json(json.loads(MODEL_META_JSON.read_text()))

    with t_card3:
        st.markdown("### Standing Scientific Disclaimers & Ethics")
        st.markdown(
            """
            1. **Honesty Contract — No Multimodal Hallucination:**
               * The project was designed with an optional `ContextFusion` architecture to ingest soil, weather, and GPS context.
               * However, our dataset audit confirmed that no image-aligned structured metadata existed in the public Kaggle sets.
               * In adherence to scientific integrity, **ContextFusion was flagged as NOT TRAINED**, and no multimodal claims are made.
            2. **Lab-to-Field Domain Gap:**
               * The training distribution includes both laboratory conditions (plain backgrounds) and field images. Laboratory leaves can enable shortcut learning; field performance may vary in complex canopy settings.
            3. **Open-Set Limitation:**
               * The model operates under a closed-set assumption across 88 classes. For uncataloged pathogens or non-leaf photos, the model's calibrated confidence guard and entropy thresholds are used to flag out-of-distribution inputs.
            4. **Explainability Bounds:**
               * Grad-CAM is an attribution technique showing convolutional layer activations (7×7 spatial resolution). It highlights visual regions influencing the prediction, but is not biological proof of causal etiology.
            """
        )
