"""
AgriFusion Sentinel — Data Leakage & Dataset Audit Explorer View.
Visualizes duplicate detection, near-duplicate hashing, split safety, and dataset distributions.
"""

from pathlib import Path
import streamlit as st
import pandas as pd
from PIL import Image

PROJECT_ROOT = Path(__file__).resolve().parent.parent
FIGURES_DIR = PROJECT_ROOT / "figures"
AUDIT_DIR = PROJECT_ROOT / "audit"


def render_audit_view():
    st.markdown("## 🛡️ Data Leakage & Dataset Integrity Audit")
    st.caption("A rigorous audit exposing data leakage, duplicate images, and split contamination across agricultural image datasets.")

    kpi1, kpi2, kpi3, kpi4 = st.columns(4)
    with kpi1:
        st.metric("Total Images Audited", "240,480")
    with kpi2:
        st.metric("Clean Images Retained", "229,716", delta="-10,764 excluded", delta_color="inverse")
    with kpi3:
        st.metric("Exact Duplicates Found", "25,096", help="Identified via exact MD5 checksum matching.")
    with kpi4:
        st.metric("Near-Duplicate Groups", "39,880", help="Clustered via channel-order invariant dHash with LSH.")

    st.markdown("---")

    col_leak, col_splits = st.columns(2)
    with col_leak:
        st.markdown(
            """
            <div class="agri-card">
                <h4 style="color: #ef4444; margin-top: 0;">🚨 The Published Split Leakage Revelation</h4>
                <p style="font-size: 14px; line-height: 1.5;">
                    Many published agricultural vision papers claim <strong>99%+ test accuracy</strong> on merged Kaggle datasets.
                    Our audit revealed that:
                </p>
                <ul>
                    <li><strong>4,579 multi-image groups</strong> crossed the original published train/test splits.</li>
                    <li>Identical leaves (re-encoded, augmented, or in different color-spaces) appeared in both training and test sets in prior literature.</li>
                    <li><strong>2,469 exact duplicate files</strong> possessed conflicting labels across datasets.</li>
                </ul>
                <p style="font-size: 13px; color: #64748b; margin-bottom: 0;">
                    <em>AgriFusion Sentinel solved this by constructing 114,943 disjoint Union-Find groups, ensuring zero leakage across splits.</em>
                </p>
            </div>
            """, unsafe_allow_html=True
        )

    with col_splits:
        st.markdown(
            """
            <div class="agri-card">
                <h4 style="color: #10b981; margin-top: 0;">✅ Group-Disjoint Split Architecture</h4>
                <p style="font-size: 14px; line-height: 1.5;">
                    Data split allocation (70% Train / 15% Validation / 15% Test) enforced strictly at the <strong>group cluster level</strong>:
                </p>
                <table style="width: 100%; font-size: 13px;">
                    <tr style="border-bottom: 1px solid #cbd5e1;"><th>Dataset</th><th>Train</th><th>Val</th><th>Test</th></tr>
                    <tr><td><strong>A (Disease)</strong></td><td>55,157</td><td>11,030</td><td>11,034</td></tr>
                    <tr><td><strong>B (Crops)</strong></td><td>595</td><td>115</td><td>119</td></tr>
                    <tr><td><strong>C (Popular Crops)</strong></td><td>108,321</td><td>21,606</td><td>21,739</td></tr>
                    <tr style="font-weight: bold; border-top: 1px solid #cbd5e1;"><td>Total Kept</td><td>164,073</td><td>32,751</td><td>32,892</td></tr>
                </table>
            </div>
            """, unsafe_allow_html=True
        )

    st.markdown("### 🖼️ Dataset Distributions & Visual Diversity")

    d_tab1, d_tab2, d_tab3, d_tab4 = st.tabs([
        "📊 Class Imbalance", "🌿 Dataset A Samples", "🌾 Dataset B & C Samples", "📐 Image Dimensions"
    ])

    with d_tab1:
        st.caption("Distribution of images across the 88 disease classes (max-to-min class imbalance ratio of 517.7×):")
        dist_img = FIGURES_DIR / "class_distribution.png"
        if dist_img.exists():
            st.image(Image.open(dist_img), caption="Class Frequencies across 88 Disease Classes", use_container_width=True)

    with d_tab2:
        st.caption("Foliar specimens from Dataset A (Alinedobrovsky Plant Disease Merged Dataset):")
        sA = FIGURES_DIR / "samples_A.png"
        if sA.exists():
            st.image(Image.open(sA), caption="Specimens from Dataset A (88 disease conditions)", use_container_width=True)

    with d_tab3:
        st.caption("Whole plant, fruit, and field specimens from Datasets B & C:")
        c_b, c_c = st.columns(2)
        with c_b:
            sB = FIGURES_DIR / "samples_B.png"
            if sB.exists():
                st.image(Image.open(sB), caption="Dataset B (Agricultural Crops)", use_container_width=True)
        with c_c:
            sC = FIGURES_DIR / "samples_C.png"
            if sC.exists():
                st.image(Image.open(sC), caption="Dataset C (140+ Crops)", use_container_width=True)

    with d_tab4:
        st.caption("Raw image resolution and aspect ratio variations before standardization:")
        s_sz = FIGURES_DIR / "image_sizes.png"
        if s_sz.exists():
            st.image(Image.open(s_sz), caption="Original Image Dimensions & Scatter", use_container_width=True)

    # Dataset audit summary table
    st.markdown("### 📑 Full Audit Summary Table")
    audit_summary_path = AUDIT_DIR / "dataset_audit_summary.csv"
    if audit_summary_path.exists():
        df_audit = pd.read_csv(audit_summary_path)
        st.dataframe(df_audit, use_container_width=True)
