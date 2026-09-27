"""
AgriFusion Sentinel — Multi-Image Batch Triage View.
Upload multiple leaf photographs simultaneously for rapid agricultural field screening.
"""

from typing import List, Tuple
from PIL import Image
import streamlit as st
import pandas as pd

from services.predictor_service import get_cached_predictor, run_batch_inference
from services.agronomy_knowledge import format_label, get_disease_info
from services.report_exporter import export_batch_csv


def render_batch_view():
    st.markdown("## 🚜 Multi-Image Field Triage")
    st.caption("Upload multiple crop photos simultaneously for rapid field-level screening and automated triage reporting.")

    predictor = get_cached_predictor()

    uploaded_files = st.file_uploader(
        "Upload multiple leaf photos (JPG, PNG, WEBP)",
        type=["jpg", "jpeg", "png", "webp", "bmp"],
        accept_multiple_files=True
    )

    if not uploaded_files:
        st.markdown(
            """
            <div class="agri-card" style="text-align: center; padding: 40px 20px;">
                <div style="font-size: 36px; margin-bottom: 8px;">📂</div>
                <h4 style="margin: 0; color: #64748b;">No Files Selected</h4>
                <p style="color: #94a3b8; font-size: 13.5px; margin: 4px 0 0 0;">Drag and drop multiple leaf photos to begin batch triage screening.</p>
            </div>
            """, unsafe_allow_html=True
        )
        return

    st.write(f"📁 **{len(uploaded_files)} images staged for evaluation.**")

    if st.button("🚀 Run Batch Triage Evaluation", type="primary"):
        images_to_eval: List[Tuple[str, Image.Image]] = []
        for uf in uploaded_files:
            try:
                img = Image.open(uf)
                images_to_eval.append((uf.name, img))
            except Exception as e:
                st.warning(f"Skipping corrupted file '{uf.name}': {e}")

        if not images_to_eval:
            st.error("No valid images could be opened.")
            return

        prog = st.progress(0, text="Executing calibrated multi-image inference...")
        batch_results = run_batch_inference(predictor, images_to_eval)
        prog.progress(100, text="Batch processing complete!")

        # Format into DataFrame
        df_rows = []
        for r in batch_results:
            info = get_disease_info(r["top_class"])
            df_rows.append({
                "Filename": r["filename"],
                "Crop": info.get("crop", "Unknown"),
                "Condition": info.get("condition", "Unknown"),
                "Pathogen": info.get("pathogen_type", "N/A"),
                "Calibrated Confidence": f"{r['confidence']*100:.1f}%",
                "Entropy (nats)": round(r["entropy"], 3),
                "Triage Status": "High Confidence" if r["status"] == "HIGH_CONFIDENCE" else "Review Needed" if r["status"] == "MODERATE_CONFIDENCE" else "OOD / Alert",
                "Raw Class": r["top_class"]
            })

        df = pd.DataFrame(df_rows)

        # Summary KPIs
        st.markdown("### 📊 Field Triage Summary")
        kpi1, kpi2, kpi3, kpi4 = st.columns(4)

        n_high = (df["Triage Status"] == "High Confidence").sum()
        n_mod = (df["Triage Status"] == "Review Needed").sum()
        n_ood = (df["Triage Status"] == "OOD / Alert").sum()

        with kpi1:
            st.metric("Total Evaluated", len(df))
        with kpi2:
            st.metric("High Confidence ✅", n_high, delta=f"{n_high/len(df)*100:.0f}%")
        with kpi3:
            st.metric("Review Needed ⚠️", n_mod, delta=f"{n_mod/len(df)*100:.0f}%", delta_color="off")
        with kpi4:
            st.metric("OOD Flags 🚨", n_ood, delta=f"{n_ood/len(df)*100:.0f}%", delta_color="inverse")

        # Interactive Table
        st.markdown("### 📋 Detailed Specimen Log")
        filter_status = st.selectbox("Filter by Status", ["All", "High Confidence", "Review Needed", "OOD / Alert"])
        filtered_df = df if filter_status == "All" else df[df["Triage Status"] == filter_status]

        st.dataframe(filtered_df, use_container_width=True)

        # Download batch CSV
        csv_data = df.to_csv(index=False)
        st.download_button(
            label="📥 Download Field Triage Summary (CSV)",
            data=csv_data,
            file_name="agrifusion_batch_triage_log.csv",
            mime="text/csv",
            use_container_width=True
        )
