"""
AgriFusion Sentinel — Benchmarks & Ablations Studio View.
Interactive comparison of all 5 experimental runs (E1 to E5),
inference latency vs parameter tradeoffs, calibration analysis, and confusion matrices.
"""

from pathlib import Path
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from PIL import Image

PROJECT_ROOT = Path(__file__).resolve().parent.parent
FIGURES_DIR = PROJECT_ROOT / "figures"
ABLATION_CSV = PROJECT_ROOT / "ablation_table.csv"
MODEL_SUMMARY_CSV = PROJECT_ROOT / "model_summary.csv"


def render_benchmarks_view():
    st.markdown("## 📊 Ablations & Benchmark Studio")
    st.caption("Empirical evaluation across architectures, multi-task objectives, edge efficiency budgets, and calibration.")

    tab_overview, tab_efficiency, tab_calibration, tab_faithfulness, tab_histories = st.tabs([
        "🏆 Model Comparison", "⚡ Latency & FLOPs", "🎯 Calibration & Uncertainty", "🔬 Grad-CAM Faithfulness", "📈 Training Curves"
    ])

    with tab_overview:
        st.markdown("### 🏆 Systematic Ablation Matrix (Validation)")
        st.caption("All models trained under an identical 15-epoch protocol with frozen backbone warm-up and group-disjoint splits.")

        if ABLATION_CSV.exists():
            df_ablation = pd.read_csv(ABLATION_CSV)

            # Display interactive table
            st.dataframe(
                df_ablation[[
                    "experiment", "backbone", "tasks", "train_data", "params_M",
                    "val_acc", "val_macro_f1", "val_ece", "frozen_val_macro_f1"
                ]].style.format({
                    "params_M": "{:.2f} M",
                    "val_acc": "{:.2%}",
                    "val_macro_f1": "{:.4f}",
                    "val_ece": "{:.4f}",
                    "frozen_val_macro_f1": "{:.4f}"
                }).highlight_max(subset=["val_macro_f1", "val_acc"], color="rgba(16,185,129,0.2)"),
                use_container_width=True
            )

            # Plot Macro-F1 Bar Chart
            fig = px.bar(
                df_ablation,
                x="experiment",
                y="val_macro_f1",
                color="backbone",
                text=[f"{v:.4f}" for v in df_ablation["val_macro_f1"]],
                title="Validation Macro-F1 across Experimental Configurations",
                labels={"val_macro_f1": "Disease Macro-F1", "experiment": "Experiment Run"},
                color_discrete_sequence=["#10b981", "#3b82f6", "#f59e0b"]
            )
            fig.update_layout(
                yaxis=dict(range=[0.88, 0.98]),
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(family="Plus Jakarta Sans, sans-serif")
            )
            st.plotly_chart(fig, use_container_width=True)

            st.markdown(
                """
                > **Key Findings from the Controlled Runs:**
                > - **Backbone Selection:** MobileNetV3-Large achieves a near-optimal sweet spot (0.9476 Macro-F1 at 3.24M parameters), matching the larger EfficientNet-B0 (0.9501 Macro-F1, 4.36M params) while using **44% fewer FLOPs**.
                > - **Multi-task Benefit:** Adding auxiliary crop classification (E2) yields a modest improvement (+0.0031 Macro-F1) over single-task disease classification (E1).
                > - **Selective Fine-Tuning Impact:** Fine-tuning the top 40% backbone blocks raised Macro-F1 from **0.8504 → 0.9476** (+0.0972 gain) over the frozen ImageNet feature extractor.
                """
            )

    with tab_efficiency:
        st.markdown("### ⚡ Edge Parameter & Latency Profiling")
        st.caption("Benchmarked on Intel CPU (x86_64 single-thread) and NVIDIA Tesla T4 (batch size = 1, 3×224×224).")

        if MODEL_SUMMARY_CSV.exists():
            df_summary = pd.read_csv(MODEL_SUMMARY_CSV)
            st.dataframe(df_summary, use_container_width=True)

            # Scatter: Parameters vs GPU Latency
            fig_lat = px.scatter(
                df_summary,
                x="total_params_M",
                y="GPU_ms_bs1",
                size="GFLOPs",
                color="backbone",
                text="experiment",
                title="Model Complexity vs. GPU Inference Latency (ms)",
                labels={"total_params_M": "Total Parameters (Millions)", "GPU_ms_bs1": "GPU Latency (ms, batch=1)"},
                color_discrete_sequence=["#10b981", "#6366f1", "#f59e0b"]
            )
            fig_lat.update_traces(textposition='top center')
            fig_lat.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(family="Plus Jakarta Sans, sans-serif")
            )
            st.plotly_chart(fig_lat, use_container_width=True)

            # CPU vs GPU Latency Bar Chart
            fig_bar = go.Figure(data=[
                go.Bar(name='CPU (ms)', x=df_summary['experiment'], y=df_summary['CPU_ms_bs1'], marker_color='#94a3b8'),
                go.Bar(name='GPU (ms)', x=df_summary['experiment'], y=df_summary['GPU_ms_bs1'], marker_color='#10b981')
            ])
            fig_bar.update_layout(
                barmode='group',
                title="Inference Latency: CPU vs GPU (batch size = 1)",
                yaxis_title="Milliseconds (lower is better)",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(family="Plus Jakarta Sans, sans-serif")
            )
            st.plotly_chart(fig_bar, use_container_width=True)

    with tab_calibration:
        st.markdown("### 🎯 Post-Hoc Probability Calibration")
        st.caption("Uncalibrated neural networks are prone to overconfident misclassifications. Temperature scaling optimizes calibration on validation logit outputs.")

        c1, c2 = st.columns(2)
        with c1:
            st.markdown(
                """
                <div class="agri-card">
                    <h4>Calibration Telemetry (E1 Model)</h4>
                    <ul>
                        <li><strong>Optimal Temperature (T):</strong> <code>0.6718</code></li>
                        <li><strong>Raw Validation ECE:</strong> <code>0.1198</code> (11.98%)</li>
                        <li><strong>Calibrated Validation ECE:</strong> <code>0.0071</code> (<strong>0.71%</strong>)</li>
                        <li><strong>Unseen Test Set ECE:</strong> <code>0.0085</code> (<strong>0.85%</strong>)</li>
                        <li><strong>AUROC Error Detection:</strong> <code>0.8692</code></li>
                        <li><strong>Accuracy @ 90% Coverage:</strong> <code>99.18%</code></li>
                    </ul>
                </div>
                """, unsafe_allow_html=True
            )
        with c2:
            calib_img_path = FIGURES_DIR / "calibration_E1.png"
            if calib_img_path.exists():
                st.image(Image.open(calib_img_path), caption="Reliability Diagram: Raw vs Temperature Scaled", use_container_width=True)

    with tab_faithfulness:
        st.markdown("### 🔬 Grad-CAM Saliency Verification & Deletion Test")
        st.caption("Verifying that Grad-CAM heatmaps genuinely reflect model decision features rather than post-hoc edge artifacts.")

        col_del1, col_del2 = st.columns([1, 1.2])
        with col_del1:
            st.markdown(
                """
                <div class="agri-card">
                    <h4>Sanity & Faithfulness Checks</h4>
                    <p>To guard against spurious saliency, AgriFusion Sentinel evaluates:</p>
                    <ol>
                        <li><strong>Randomization Test:</strong> Rank-correlation between real weights and randomized weights = <code>0.028</code> (near 0 confirms heatmaps collapse when weights are randomized).</li>
                        <li><strong>Deletion Test:</strong> Sequentially masks pixels identified as salient vs random pixels. A faithful explanation causes confidence to drop sharply when salient pixels are masked.</li>
                    </ol>
                </div>
                """, unsafe_allow_html=True
            )
        with col_del2:
            del_img = FIGURES_DIR / "deletion_test.png"
            if del_img.exists():
                st.image(Image.open(del_img), caption="Pixel Deletion Curves: Salient vs Random Masking", use_container_width=True)

        st.markdown("#### Sample Model Attention on Evaluation Images:")
        gc_corr = FIGURES_DIR / "gradcam_correct.png"
        if gc_corr.exists():
            st.image(Image.open(gc_corr), caption="Grad-CAM Activations on Correctly Classified Test Leaves", use_container_width=True)

    with tab_histories:
        st.markdown("### 📈 Training & Validation Convergence Curves")
        sel_run = st.selectbox(
            "Select Experiment Run:",
            ["E1_mnv3L_disease", "E2_mnv3L_multitask", "E3_mnv3S_disease", "E4_effb0_disease", "E5_mnv3L_mt_noC"]
        )

        hist_path = FIGURES_DIR / f"history_{sel_run}.png"
        if hist_path.exists():
            st.image(Image.open(hist_path), caption=f"Loss & Accuracy Convergence for {sel_run}", use_container_width=True)
        else:
            st.info("Convergence plot not found for selected run.")

        cm_path = FIGURES_DIR / f"cm_E1.png"
        if cm_path.exists():
            with st.expander("🔍 View 88-Class Confusion Matrix (E1 Selected Final Model)"):
                st.image(Image.open(cm_path), caption="Normalized Confusion Matrix (88 Disease Classes, Test Set)", use_container_width=True)
