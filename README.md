# AgriFusion Sentinel 🌾

**An explainable crop-disease image classification and field-triage research prototype with a Streamlit interface and edge-oriented model exports.**

> **Research and decision-support prototype only.** This project does not replace agricultural extension officers, plant pathologists, or laboratory confirmation. Its output is a model prediction, not proof of a disease.

## Overview

AgriFusion Sentinel uses an image-only MobileNetV3-Large classifier for 88 configured crop/disease labels. The Streamlit application exposes five views:

1. Foliar Diagnostic Studio
2. Multi-Image Field Triage
3. Ablations & Benchmarks
4. Data Leakage Audit
5. Model Card & Integrity

The repository also contains a research notebook, data-audit outputs, experiment comparisons, figures, exported model formats, and a model card.

## Model at a glance

| Item | Recorded implementation |
|---|---|
| Selected experiment | `E1_mnv3L_disease` |
| Backbone | MobileNetV3-Large |
| Initial weights | ImageNet MobileNet_V3_Large_Weights.IMAGENET1K_V2 |
| Input size | 224 × 224 |
| Number of disease labels | 88 |
| Parameters | 3.241 million |
| Checkpoint footprint | 12.56 MB (model card) |
| Calibration | Temperature scaling; T = 0.6718 |
| Inference exports | PyTorch state dict, TorchScript, ONNX |
| Interface | Streamlit |

The model card identifies the selected model as **image-only**. The `ContextFusion` branch was not trained because image-aligned structured metadata was not available in the public datasets.

## Application architecture

```text
Streamlit app.py
      |
      +--> UI theme and shared components
      |
      +--> Diagnostic Studio
      |       |
      |       +--> Predictor service
      |       +--> Preprocessing / MobileNetV3-Large
      |       +--> Grad-CAM and calibration
      |       +--> Agronomy knowledge reference
      |       +--> HTML/PDF/JSON report export
      |
      +--> Multi-image field triage
      +--> Ablation and benchmark views
      +--> Dataset audit view
      +--> Model card and integrity view
```

### Repository structure

```text
AgriFusion/
├── app.py
├── streamlit_app.py
├── requirements.txt
├── config.json
├── agrifusion-sentinel.ipynb
├── ablation_table.csv
├── model_summary.csv
├── conclusions.md
├── research_log.md
├── ui/
├── views/
├── services/
├── demo_samples/
├── audit/
├── figures/
└── export/final/
    ├── model_weights.pt
    ├── model_torchscript.pt
    ├── model.onnx
    ├── calibration.json
    ├── class_maps.json
    ├── preprocess_config.json
    ├── model_meta.json
    ├── model_card.md
    └── EXPORT_MANIFEST.json
```

## Recorded evaluation

The values below come from `export/final/model_card.md`, `model_meta.json`, and `conclusions.md`. They describe the recorded experiment, not guaranteed field performance.

### Selected model — E1 MobileNetV3-Large

| Metric | Recorded value |
|---|---:|
| Held-out test images | 11,034 |
| Accuracy | 96.66% |
| Balanced accuracy | 93.83% |
| Macro F1 | 0.9354 |
| Weighted F1 | 0.9668 |
| Top-5 accuracy | 99.66% |
| ECE after cross-fitted temperature scaling | 0.0085 |
| Temperature | 0.6718 |

The model card records validation disease macro-F1 of 0.9476. The conclusions file records other experiment variants; the selected exported checkpoint is E1, not the highest validation-score variant in every experiment.

### Dataset audit and generalisation caveats

The recorded audit/conclusions report:

- 240,480 readable images audited; 229,716 retained.
- 25,096 exact duplicate files.
- 39,880 near-duplicate groups.
- 4,579 groups crossing the original published splits.
- 2,469 exact duplicate pairs with different raw labels.
- 107 groups with conflicting disease labels.
- 34,069 groups with conflicting crop labels.

The cross-dataset crop result recorded in `conclusions.md` is materially weaker than the selected disease test result: for the A∪B to C crop evaluation (`n = 6,121`), accuracy is 34.47% and macro F1 is 0.3580. This is a different task/evaluation and should not be conflated with the disease-classification test result.

### Export verification status

The committed `EXPORT_MANIFEST.json` records:

- TorchScript maximum absolute difference: 0.
- ONNX verification: **not performed** because onnxruntime was not installed when the export manifest was generated.

Therefore, the ONNX file is present but its numerical equivalence was not verified in that manifest. Do not describe ONNX as validated until a runtime comparison is completed.

## Visual results

The repository includes experiment and explanation figures. They are not necessarily screenshots of the Streamlit interface.

### Dataset samples

![Sample images](figures/samples_A.png)

### Grad-CAM example

![Grad-CAM example](figures/gradcam_correct.png)

### Calibration plot

![Calibration plot](figures/calibration_E1.png)

### Confusion matrix

![Confusion matrix](figures/cm_E1_mnv3L_disease.png)

## Requirements

The committed `requirements.txt` lists Streamlit, PyTorch, torchvision, Pillow, NumPy, pandas, Plotly, and Matplotlib. It does not fully pin dependency versions. The repository targets Python 3.10+ in its existing documentation; select a compatible PyTorch build for your CPU/CUDA environment.

## Installation

```bash
git clone https://github.com/joyghatak/AgriFusion.git
cd AgriFusion
python -m venv .venv
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

Install PyTorch/torchvision using the [official PyTorch selector](https://pytorch.org/get-started/locally/), then install the remaining listed dependencies:

```bash
pip install -r requirements.txt
```

## Run the application

The repository's main application entry point is `app.py`:

```bash
streamlit run app.py
```

The app runs locally at the URL printed by Streamlit, typically `http://localhost:8501`.

## Demo samples

The `demo_samples/` directory contains a sample index and nine sample images, including apple, corn, peach, potato, soybean, and tomato examples. Use these for interface demonstrations; they are not a substitute for a representative external evaluation set.

## Reproducing the research

The notebook is `agrifusion-sentinel.ipynb`. The repository contains audit tables, the ablation matrix, model summary, model metadata, and a research log. Dataset files are not fully bundled as a self-contained training dataset. Before rerunning the notebook, inspect its data-source configuration and obtain datasets under their original terms.

## Limitations and responsible use

- The model is trained on public image datasets; field performance is not established by the held-out test result.
- Folder-derived labels and cross-dataset label mapping require careful interpretation; the audit contains conflicting labels and crop-label conflicts.
- The recorded cross-dataset crop result is weak (macro F1 0.3580).
- Closed-set classification still returns a class for unfamiliar inputs; low-confidence flags are not a guaranteed out-of-distribution detector.
- Grad-CAM indicates model activation patterns, not causal disease evidence.
- Temperature scaling on the recorded validation procedure does not guarantee calibration under distribution shift.
- The ContextFusion component was not trained; this is an image-only model.
- ONNX numerical verification is pending in the committed export manifest.

## Dataset and attribution

The repository's audit and research artefacts describe multiple public datasets. Consult the notebook, audit files, and original dataset providers for precise dataset attribution, licences, and citation instructions before reuse.

## License

No top-level `LICENSE` file was present in the inspected repository. Confirm code and dataset redistribution rights before selecting a licence.
