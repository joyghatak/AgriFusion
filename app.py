"""
AgriFusion Sentinel — Main Streamlit Application Entrypoint.
Production-grade, edge-optimized, calibrated crop disease triage system.
"""

import sys
from pathlib import Path
import streamlit as st

# Setup paths
PROJECT_ROOT = Path(__file__).resolve().parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
EXPORT_DIR = PROJECT_ROOT / "export" / "final"
if str(EXPORT_DIR) not in sys.path:
    sys.path.insert(0, str(EXPORT_DIR))

# Streamlit Page Configuration
st.set_page_config(
    page_title="AgriFusion Sentinel | AI Crop Diagnostic System",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply Theme & Styling
from ui.theme import apply_custom_theme
from ui.components import render_hero
from services.predictor_service import get_cached_predictor

from views.diagnose_view import render_diagnose_view
from views.batch_view import render_batch_view
from views.benchmarks_view import render_benchmarks_view
from views.audit_view import render_audit_view
from views.model_card_view import render_model_card_view


def main():
    apply_custom_theme()

    # Sidebar Navigation & Telemetry
    with st.sidebar:
        st.markdown(
            """
            <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 16px;">
                <div style="font-size: 32px;">🌾</div>
                <div>
                    <h2 style="margin: 0; font-size: 19px; font-weight: 800; color: #10b981;">AgriFusion Sentinel</h2>
                    <span style="font-size: 11px; text-transform: uppercase; color: #94a3b8; font-weight: 700; letter-spacing: 0.05em;">Edge AI Diagnostic Platform</span>
                </div>
            </div>
            """, unsafe_allow_html=True
        )

        st.markdown("---")

        nav_choice = st.radio(
            "Navigation Menu",
            [
                "🔍 Foliar Diagnostic Studio",
                "🚜 Multi-Image Field Triage",
                "📊 Ablations & Benchmarks",
                "🛡️ Data Leakage Audit",
                "📜 Model Card & Integrity"
            ],
            index=0
        )

        st.markdown("---")
        st.markdown("#### ⚙️ Diagnostic Settings")
        low_conf_thresh = st.slider(
            "Low-Confidence Flag Threshold",
            min_value=0.30,
            max_value=0.80,
            value=0.50,
            step=0.05,
            help="Probabilities below this threshold trigger an Out-of-Distribution or low-confidence triage warning."
        )
        st.session_state["low_conf_thresh"] = low_conf_thresh

        st.markdown("---")
        st.markdown("#### 📡 System Status")
        st.markdown(
            """
            <div style="font-size: 12.5px; line-height: 1.6; color: #94a3b8;">
                <div>🟢 <strong>Model:</strong> MobileNetV3-Large</div>
                <div>⚡ <strong>Parameters:</strong> 3.24M (Edge Ready)</div>
                <div>🎯 <strong>Calibrated:</strong> Yes (T = 0.672)</div>
                <div>🛡️ <strong>Leakage Audit:</strong> Group Disjoint</div>
                <div>💻 <strong>Engine:</strong> PyTorch & Grad-CAM</div>
            </div>
            """, unsafe_allow_html=True
        )

        st.markdown("---")
        st.caption("AgriFusion Sentinel v2.4 | Research Decision Support Prototype")

    # Main Area Render
    render_hero(
        title="AgriFusion Sentinel",
        subtitle="Edge-deployable, calibrated foliar disease diagnosis and triage with verified data-leakage auditing.",
        badge="Edge Production Model E1 (3.24M Params)"
    )

    if nav_choice == "🔍 Foliar Diagnostic Studio":
        render_diagnose_view()
    elif nav_choice == "🚜 Multi-Image Field Triage":
        render_batch_view()
    elif nav_choice == "📊 Ablations & Benchmarks":
        render_benchmarks_view()
    elif nav_choice == "🛡️ Data Leakage Audit":
        render_audit_view()
    elif nav_choice == "📜 Model Card & Integrity":
        render_model_card_view()


if __name__ == "__main__":
    main()
