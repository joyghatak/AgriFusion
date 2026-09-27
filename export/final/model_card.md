# Model card — AgriFusion Sentinel (E1_mnv3L_disease)

- Backbone: mobilenet_v3_large (imagenet:MobileNet_V3_Large_Weights.IMAGENET1K_V2); params 3.241 M
- Tasks: disease; image-only (no ContextFusion)
- Classes: 88 disease
- Training data: datasets ['A'], group-aware split, seed 42
- Validation disease macro-F1: 0.9475567495450705
- Test (single evaluation): {"n": 11034, "accuracy": 0.966557911908646, "balanced_accuracy": 0.938296519920678, "macro_f1": 0.935379498022018, "weighted_f1": 0.9668269860426207, "top5_accuracy": 0.9965560993293456, "nll": 0.14325381815433502, "ece": 0.008517548145457281, "brier": 0.05386600772145452}
- Temperature: 0.6718

## Intended use
Research / hackathon decision-support prototype for plant-disease image triage.

## Limitations
- Trained on public Kaggle images; field performance is not validated.
- Crop labels for the disease dataset are parsed from folder names (see audit/label_mapping_review.csv).
- Grad-CAM shows model attention, not causal disease evidence.
- Out-of-distribution images (non-plant, unseen crops/diseases) still receive a prediction; use the low-confidence flag.