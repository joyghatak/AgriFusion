# 🌾 AgriFusion Sentinel: Edge-Deployable, Calibrated Crop Disease Diagnosis

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://streamlit.io)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.0%2B-red.svg)](https://pytorch.org/)
[![MobileNetV3](https://img.shields.io/badge/Architecture-MobileNetV3--Large-green.svg)](https://arxiv.org/abs/1905.02244)
[![Zero Leakage](https://img.shields.io/badge/Audit-Group--Disjoint-emerald.svg)]()

> **AgriFusion Sentinel** is an edge-optimized, calibrated, and explainable deep learning decision-support platform for crop disease diagnosis and multi-image field triage.
> Built under a strict **scientific honesty contract**, the system features full data-leakage auditing (MD5 + LSH perceptual hashing), post-hoc temperature scaling calibration (ECE: 0.0085), and Grad-CAM visual explainability with deletion and randomization sanity checks.

---

## 🚀 Key Features

1. **🔬 Foliar Diagnostic Studio**:
   - Single-image triage with drag-and-drop upload, live camera capture, or 1-click verified sample gallery (9 pre-loaded field specimens).
   - Calibrated posterior probabilities using cross-fitted temperature scaling ($T = 0.672$).
   - Interactive Grad-CAM Saliency Studio with customizable colormaps (`jet`, `viridis`, `inferno`, `plasma`), opacity slider, and background noise suppression.
   - Comprehensive Agronomic Action Plans (Pathogen profile, Cultural sanitation, Organic remedies, Targeted chemicals, and Seasonal prevention).
   - One-click Printable Clinical-Style Agronomy Assessment Reports (HTML/PDF), JSON Telemetry packages, and Differential CSVs.

2. **🚜 Multi-Image Field Triage**:
   - Batch screening of dozens of crop photographs simultaneously.
   - Automated KPI tracking (High Confidence, Review Needed, Out-of-Distribution Flags).
   - Filterable, searchable diagnostic data table with full CSV field log export.

3. **📊 Ablations & Benchmark Studio**:
   - Direct empirical comparison of all 5 experimental runs (E1 to E5).
   - Interactive Plotly visualizations for Macro-F1 across backbones, latency profiling (CPU vs GPU ms per image), and FLOPs.
   - Reliability diagrams and ECE metrics before vs. after temperature scaling.
   - Grad-CAM faithfulness deletion curves and full 88-class confusion matrix explorer.

4. **🛡️ Data Leakage & Dataset Audit Explorer**:
   - Transparent reporting on 240,480 audited images, exposing 25,096 exact duplicates and 39,880 near-duplicate groups.
   - Unveils the critical published split leakage flaw in existing literature (4,579 multi-image groups crossing published splits).
   - Detailed class imbalance and dataset distribution analysis.

5. **📜 Model Card & Research Integrity Hub**:
   - Complete technical specifications, parameters (3.24M), GFLOPs (0.429), and edge latency benchmarks.
   - Adherence to zero multimodal hallucination: explicit transparency that `ContextFusion` was not trained because image-aligned structured metadata was absent in public Kaggle datasets.

---

## 🛠️ Technology Stack

- **Frontend & App Framework**: [Streamlit](https://streamlit.io/) (v1.57+), Plotly, Matplotlib, HTML5/CSS3.
- **Deep Learning Framework**: [PyTorch](https://pytorch.org/), [TorchVision](https://pytorch.org/vision/).
- **Edge Model**: MobileNetV3-Large (3.24M parameters, 12.56 MB footprint).
- **Deployment Artifacts**: PyTorch State Dict, TorchScript graph (`.pt`), ONNX graph (`.onnx`).
- **Explainability**: Custom Grad-CAM hook engine with bilinear interpolation and saliency normalization.

---

## 📦 Installation & Quickstart

### 1. Clone & Enter Directory
```bash
cd agrifusion_runs
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Launch the Streamlit Web Application
```bash
streamlit run app.py
```
*The application will automatically start on `http://localhost:8501`.*

---

## 📂 Project Structure

```text
agrifusion_runs/
├── app.py                            # Streamlit Master Entrypoint
├── requirements.txt                  # Production dependencies
├── config.json                       # Central training & model configuration
├── ablation_table.csv                # Full experimental ablation matrix
├── model_summary.csv                 # Edge latency, params, and FLOPs benchmarks
├── conclusions.md                    # Auto-generated experiment conclusions
├── research_log.md                   # Real-time research log
│
├── .streamlit/
│   └── config.toml                   # Streamlit UI & theme settings
│
├── ui/
│   ├── __init__.py
│   ├── theme.py                      # CSS styling tokens, card styles, fonts
│   └── components.py                 # Hero banner, Plotly gauge, bar charts, triage cards
│
├── services/
│   ├── __init__.py
│   ├── predictor_service.py          # Cached model wrapper, Grad-CAM, risk-coverage triage
│   ├── agronomy_knowledge.py         # 88-class disease ontology & treatment recommendations
│   └── report_exporter.py            # Clinical HTML/PDF report & JSON telemetry generator
│
├── views/
│   ├── __init__.py
│   ├── diagnose_view.py              # Foliar diagnostic studio & Grad-CAM visualizer
│   ├── batch_view.py                 # Multi-image field triage & CSV export
│   ├── benchmarks_view.py            # Ablation comparison, latency charts, training curves
│   ├── audit_view.py                 # Data leakage audit & group-disjoint split review
│   └── model_card_view.py            # Model card, deployment specs & ethical disclosures
│
├── demo_samples/                     # Pre-indexed real dataset images for 1-click testing
│   ├── samples.json
│   ├── Apple__scab.jpg
│   ├── Corn__common_rust.jpg
│   ├── Corn__gray_leaf_spot.jpg
│   ├── Peach__bacterial_spot.jpg
│   ├── Potato__late_blight.jpg
│   ├── Soybean__healthy.jpg
│   ├── Tomato__early_blight.jpg
│   ├── Tomato__leaf_mold.jpg
│   └── Tomato__spider_mites.jpg
│
├── export/final/                     # Production deployment artifacts
│   ├── model_weights.pt              # PyTorch weights (13.1 MB)
│   ├── model_torchscript.pt          # TorchScript C++ graph (13.5 MB)
│   ├── model.onnx                    # ONNX runtime model (12.9 MB)
│   ├── calibration.json              # Temperature scaling factor (T = 0.672)
│   ├── class_maps.json               # 88 disease class mappings
│   ├── preprocess_config.json        # Normalization and image size parameters
│   └── model_meta.json               # Complete model metadata
│
├── figures/                          # Experimental visual assets
│   ├── calibration_E1.png
│   ├── cm_E1.png
│   ├── deletion_test.png
│   ├── gradcam_correct.png
│   └── history_*.png
│
└── audit/                            # Detailed data integrity and split records
```

---

## 🎯 Experimental Performance Summary

| Metric | Selected Final Model (`E1_mnv3L_disease`) |
| :--- | :--- |
| **Backbone Architecture** | MobileNetV3-Large |
| **Parameters** | **3.241 M** (3.081 M trainable) |
| **Model Checkpoint Size** | **12.56 MB** |
| **Inference FLOPs** | **0.429 GFLOPs** (3×224×224) |
| **GPU Latency (Tesla T4)** | **6.13 ms** (batch size = 1) |
| **CPU Latency (x86_64)** | **23.62 ms** (batch size = 1) |
| **Held-Out Test Accuracy** | **96.66%** |
| **Disease Macro-F1** | **0.9354** |
| **Top-5 Accuracy** | **99.66%** |
| **Uncalibrated ECE** | 11.84% |
| **Calibrated ECE ($T=0.672$)** | **0.85%** (Reliable posterior confidence) |

---

## ⚠️ Standing Limitations & Ethical Disclosures

1. **Research Prototype**: AgriFusion Sentinel is an AI decision-support prototype. It does not replace on-site agricultural extension officers, certified plant pathologists, or laboratory assay confirmation.
2. **Lab-to-Field Gap**: The underlying merged datasets contain lab-imaged leaves with uniform backgrounds as well as field photos. Real-world performance under extreme clutter, shadow, and varied lighting may differ.
3. **Closed-Set Classification**: The model maps inputs to 88 cataloged conditions. For novel, unseen pathogens or non-leaf photos, users must observe the **Low-Confidence / OOD Triage Alert**.
4. **Grad-CAM Interpretation**: Visual heatmaps indicate convolutional activation gradients. They reflect where the model attended, not causal biochemical proof of infection.
