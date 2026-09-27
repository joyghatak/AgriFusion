# AgriFusion Sentinel — Research Log

Created 2026-09-24 08:58:59

## [2026-09-24 08:58:59] Environment

Python 3.12.13, torch 2.10.0+cu128, torchvision 0.25.0+cu128, device cuda (Tesla T4), AMP True, FAST_DEV_RUN False, seed 42.

## [2026-09-24 09:07:01] Datasets

- A: `alinedobrovsky/plant-disease-classification-merged-dataset` → `/kaggle/input/datasets/alinedobrovsky/plant-disease-classification-merged-dataset`
- B: `mdwaquarazam/agricultural-crops-image-classification` → `/kaggle/input/datasets/mdwaquarazam/agricultural-crops-image-classification`
- C: `omrathod2003/140-most-popular-crops-image-dataset` → `/kaggle/input/datasets/omrathod2003/140-most-popular-crops-image-dataset`

## [2026-09-24 09:12:27] Structured-context audit

Candidates: none. CONTEXT_AVAILABLE = False.

## [2026-09-24 09:33:34] Dataset audit

- **A** claimed 88 classes, >76,000 images, ~17.6 GB → found 88 labels, 79,086 images (79,086 readable), 17.656 GB, imbalance max/min = 517.7
- **B** claimed 30 classes → found 30 labels, 829 images (829 readable), 0.078 GB, imbalance max/min = 1.9
- **C** claimed 139 (or 140) classes, ~250 img/class → found 557 labels, 160,565 images (160,565 readable), 12.01 GB, imbalance max/min = 13.7

Full table: `audit/dataset_audit_summary.csv`. Hierarchical label folders: {'A': False, 'B': False, 'C': True}.

## [2026-09-24 09:33:35] Label compatibility

- Dataset A images with a verifiable crop label: 100.0%
- Crop classes with ≥20 images: 576 (masked below threshold: 0)
- Crop overlap: {'A∩B∩C': 8, 'A∩B': 12, 'A∩C': 14, 'B∩C': 16, 'A only': 5, 'B only': 10, 'C only': 535}
- **Multi-task (crop + disease) supported: True**
- Crops usable for A∪B → C cross-dataset test: 22
- Disease spelling merges: 0; plural merges: {'soybeans': 'soybean', 'pomegranates': 'pomegranate', 'almonds': 'almond', 'cloves': 'clove', 'potatoes': 'potato', 'papayas': 'papaya', 'pineapples': 'pineapple', 'coconuts': 'coconut', 'olives': 'olive', 'apples': 'apple', 'tomatoes': 'tomato', 'bananas': 'banana', 'strawberries': 'strawberry'}

## [2026-09-24 09:59:15] Leakage audit

- exact-duplicate files: 25096
- exact dups spanning datasets: 0
- exact dups with different raw labels: 2469
- multi-image groups: 39880
- groups spanning datasets: 126
- groups with conflicting disease labels: 107
- groups with conflicting crop labels: 34069
- groups crossing ORIGINAL splits (leak in published split): 4579
- links: {'exact': 13278, 'near_duplicate': 112152}
- exclusions: {'exact_duplicate_within_label': 10153, 'conflicting_disease_labels_in_group': 611}
- kept: 229,716

## [2026-09-24 10:01:16] Splits

| dataset | test | train | val |
|---|---|---|---|
| A | 11034 | 55157 | 11030 |
| B | 119 | 595 | 115 |
| C | 21739 | 108321 | 21606 |

Disease classes 88, crop classes 576; group-disjointness assertion passed; seed 42.

## [2026-09-24 10:01:25] ContextFusion

NOT TRAINED: no verified image-aligned structured context. No multimodal results are claimed.

## [2026-09-24 10:02:30] Pre-training summary

### Pre-training summary
**Discovered**
- Readable images: 240,480; kept after leakage policy: 229,716; groups: 114,943
- Disease classes (A): 88; crop classes: 576; A crop-label coverage 100.0%
- Leakage: {'exact-duplicate files': 25096, 'exact dups spanning datasets': 0, 'exact dups with different raw labels': 2469, 'multi-image groups': 39880, 'groups spanning datasets': 126, 'groups with conflicting disease labels': 107, 'groups with conflicting crop labels': 34069, 'groups crossing ORIGINAL splits (leak in published split)': 4579}
- Structured context available: False

**Architecture supported by the data**
- Disease baseline: yes · Multi-task crop+disease: True · ContextFusion: False
- Experiments to run: ['E1_mnv3L_disease', 'E2_mnv3L_multitask', 'E3_mnv3S_disease', 'E4_effb0_disease', 'E5_mnv3L_mt_noC']; skipped: none

**Still unverified**
- Heuristic crop parsing for A (`crop_method` ≠ separator) — review `audit/label_mapping_review.csv`
- Near-duplicate detection misses heavy crops/rotations; lab-vs-field provenance of A images is not labelled
- Pretrained-weight availability: checked when each model is built (see `weights_status`)

**Next step**
- Train 5 experiment(s); batch 96 × accumulation 1; AMP True
- Measured throughput ≈ 359 img/s (MobileNetV3-L, fine-tune mode) → ≈ 7.6 min per epoch over all train images
  (max 15 epochs per experiment; frozen epochs are faster)

## [2026-09-24 10:44:09] Experiment E1_mnv3L_disease

status completed; 41.3 min; epochs 15; params 3.241 M; weights imagenet:MobileNet_V3_Large_Weights.IMAGENET1K_V2

Validation: {"val_disease_accuracy": 0.9696, "val_disease_balanced_accuracy": 0.95, "val_disease_macro_f1": 0.9476, "val_disease_weighted_f1": 0.9698, "val_disease_top5_accuracy": 0.9965, "val_disease_nll": 0.2443, "val_disease_ece": 0.1198, "val_disease_brier": 0.0668}

## [2026-09-24 10:44:43] Grad-CAM checks (E1, val)

| fraction_removed | mean_conf_drop_salient | mean_conf_drop_random | salient_minus_random |
|---|---|---|---|
| 0.0500 | 0.0626 | 0.1316 | -0.0691 |
| 0.1000 | 0.0817 | 0.1915 | -0.1098 |
| 0.2000 | 0.1537 | 0.3286 | -0.1749 |
| 0.3000 | 0.1948 | 0.4509 | -0.2561 |
| 0.5000 | 0.3462 | 0.6970 | -0.3508 |

Randomisation rank-correlation: 0.028 (n=64).

## [2026-09-24 10:44:45] Calibration (E1, val)

{
 "T_full_val": 0.6718106865882874,
 "crossfit_T": [
  0.6728876829147339,
  0.6709038615226746
 ],
 "crossfit_ece_before": 0.11995292330594896,
 "crossfit_ece_after": 0.007052206557469286,
 "crossfit_nll_before": 0.24430593103170395,
 "crossfit_nll_after": 0.1335442066192627,
 "AURC": 0.008822050727638675,
 "AUROC_error_detection_maxprob": 0.8691512982074201,
 "AUROC_error_detection_entropy": 0.8500102572690543,
 "accuracy_at_90pct_coverage": 0.9918404351767905,
 "accuracy_at_80pct_coverage": 0.9924070716228468
}

## [2026-09-24 12:46:02] Experiment E2_mnv3L_multitask

status completed; 120.2 min; epochs 15; params 3.389 M; weights imagenet:MobileNet_V3_Large_Weights.IMAGENET1K_V2

Validation: {"val_disease_accuracy": 0.9708, "val_disease_balanced_accuracy": 0.9532, "val_disease_macro_f1": 0.9507, "val_disease_weighted_f1": 0.9709, "val_disease_top5_accuracy": 0.9973, "val_disease_nll": 0.2322, "val_disease_ece": 0.1177, "val_disease_brier": 0.0637, "val_crop_accuracy": 0.7311, "val_crop_balanced_accuracy": 0.6133, "val_crop_macro_f1": 0.6076, "val_crop_weighted_f1": 0.7329, "val_crop_top5_accuracy": 0.8567, "val_crop_nll": 1.379, "val_crop_ece": 0.0773, "val_crop_brier": 0.3682}

## [2026-09-24 13:28:24] Experiment E3_mnv3S_disease

status completed; 41.7 min; epochs 15; params 1.098 M; weights imagenet:MobileNet_V3_Small_Weights.IMAGENET1K_V1

Validation: {"val_disease_accuracy": 0.9555, "val_disease_balanced_accuracy": 0.9405, "val_disease_macro_f1": 0.9327, "val_disease_weighted_f1": 0.9559, "val_disease_top5_accuracy": 0.9975, "val_disease_nll": 0.2849, "val_disease_ece": 0.1329, "val_disease_brier": 0.0923}

## [2026-09-24 14:12:19] Experiment E4_effb0_disease

status completed; 43.1 min; epochs 15; params 4.359 M; weights imagenet:EfficientNet_B0_Weights.IMAGENET1K_V1

Validation: {"val_disease_accuracy": 0.9709, "val_disease_balanced_accuracy": 0.9552, "val_disease_macro_f1": 0.9501, "val_disease_weighted_f1": 0.971, "val_disease_top5_accuracy": 0.9978, "val_disease_nll": 0.2342, "val_disease_ece": 0.1149, "val_disease_brier": 0.0647}

## [2026-09-24 14:54:47] Experiment E5_mnv3L_mt_noC

status completed; 42.1 min; epochs 15; params 3.389 M; weights imagenet:MobileNet_V3_Large_Weights.IMAGENET1K_V2

Validation: {"val_disease_accuracy": 0.9701, "val_disease_balanced_accuracy": 0.9518, "val_disease_macro_f1": 0.9485, "val_disease_weighted_f1": 0.9703, "val_disease_top5_accuracy": 0.9974, "val_disease_nll": 0.2361, "val_disease_ece": 0.1195, "val_disease_brier": 0.0658, "val_crop_accuracy": 0.9932, "val_crop_balanced_accuracy": 0.9014, "val_crop_macro_f1": 0.8963, "val_crop_weighted_f1": 0.9932, "val_crop_top5_accuracy": 0.9989, "val_crop_nll": 0.0596, "val_crop_ece": 0.0325, "val_crop_brier": 0.012}

## [2026-09-24 14:54:47] Ablation table (validation)

| experiment | backbone | tasks | train_data | fusion | status | pretrained | params_M | ckpt_MB | train_min | val_acc | val_bal_acc | val_macro_f1 | val_weighted_f1 | val_ece | val_crop_macro_f1 | frozen_val_macro_f1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_mnv3L_disease | mobilenet_v3_large | disease | A | none | completed | True | 3.2410 | 12.5600 | 41.3400 | 0.9696 | 0.9500 | 0.9476 | 0.9698 | 0.1198 |  | 0.8504 |
| E2_mnv3L_multitask | mobilenet_v3_large | disease+crop | A+B+C | none | completed | True | 3.3890 | 13.1500 | 120.1600 | 0.9708 | 0.9532 | 0.9507 | 0.9709 | 0.1177 | 0.6076 | 0.8387 |
| E3_mnv3S_disease | mobilenet_v3_small | disease | A | none | completed | True | 1.0980 | 4.3200 | 41.7000 | 0.9555 | 0.9405 | 0.9327 | 0.9559 | 0.1329 |  | 0.8309 |
| E4_effb0_disease | efficientnet_b0 | disease | A | none | completed | True | 4.3590 | 16.9200 | 43.0500 | 0.9709 | 0.9552 | 0.9501 | 0.9710 | 0.1149 |  | 0.8597 |
| E5_mnv3L_mt_noC | mobilenet_v3_large | disease+crop | A+B | none | completed | True | 3.3890 | 13.1500 | 42.1400 | 0.9701 | 0.9518 | 0.9485 | 0.9703 | 0.1195 | 0.8963 | 0.8315 |

## [2026-09-24 14:55:14] Cross-dataset evaluation

{
 "A\u222aB \u2192 C crop": {
  "n": 6121,
  "accuracy": 0.344714915863421,
  "balanced_accuracy": 0.34431435165420027,
  "macro_f1": 0.3580121437116584,
  "weighted_f1": 0.3573952153406435,
  "top5_accuracy": 0.5603659532756086,
  "nll": 3.1792396728277335,
  "ece": 0.19952122260714308,
  "brier": 0.8372636300557917,
  "n_crops_evaluated": 22
 },
 "E2 crop head by source (val)": [
  {
   "by": "dataset",
   "value": "A",
   "n": 11030,
   "accuracy": 0.9926563916591115,
   "macro_f1": 0.989510796304138
  },
  {
   "by": "dataset",
   "value": "B",
   "n": 115,
   "accuracy": 0.5043478260869565,
   "macro_f1": 0.5148677248677248
  },
  {
   "by": "dataset",
   "value": "C",
   "n": 21606,
   "accuracy": 0.5987225770619272,
   "macro_f1": 0.5976923404569404
  }
 ],
 "A lab\u2194field": "NOT POSSIBLE \u2014 no per-image provenance column found"
}

## [2026-09-24 14:55:14] Final model selection

Selected **E1_mnv3L_disease** — val macro-F1 0.9476, 3.241 M params (candidates: [('E2_mnv3L_multitask', 0.9507, 3.389), ('E4_effb0_disease', 0.9501, 4.359), ('E5_mnv3L_mt_noC', 0.9485, 3.389), ('E1_mnv3L_disease', 0.9476, 3.241), ('E3_mnv3S_disease', 0.9327, 1.098)]).

## [2026-09-24 14:56:12] TEST results — E1_mnv3L_disease

{
 "disease_uncalibrated": {
  "n": 11034,
  "accuracy": 0.966557911908646,
  "balanced_accuracy": 0.938296519920678,
  "macro_f1": 0.935379498022018,
  "weighted_f1": 0.9668269860426207,
  "top5_accuracy": 0.9965560993293456,
  "nll": 0.25248685479164124,
  "ece": 0.11840478906018678,
  "brier": 0.071319978551115
 },
 "disease_temperature_scaled": {
  "n": 11034,
  "accuracy": 0.966557911908646,
  "balanced_accuracy": 0.938296519920678,
  "macro_f1": 0.935379498022018,
  "weighted_f1": 0.9668269860426207,
  "top5_accuracy": 0.9965560993293456,
  "nll": 0.14325381815433502,
  "ece": 0.008517548145457281,
  "brier": 0.05386600772145452
 },
 "temperature": 0.6718106865882874
}

## [2026-09-24 14:56:54] Model summary

CPU: x86_64 (4 threads, torch threads 2) | GPU: Tesla T4

| experiment | backbone | input | total_params_M | trainable_params_M(final phase) | checkpoint_MB | weights_fp32_MB | GFLOPs | CPU_ms_bs1 | GPU_ms_bs1 | pretrained |
|---|---|---|---|---|---|---|---|---|---|---|
| E1_mnv3L_disease | mobilenet_v3_large | 3×224×224 | 3.2410 | 3.0810 | 12.5600 | 12.5600 | 0.4290 | 23.6200 | 6.1300 | True |
| E2_mnv3L_multitask | mobilenet_v3_large | 3×224×224 | 3.3890 | 3.2290 | 13.1500 | 13.1300 | 0.4290 | 23.9200 | 6.1000 | True |
| E3_mnv3S_disease | mobilenet_v3_small | 3×224×224 | 1.0980 | 0.9590 | 4.3200 | 4.3200 | 0.1100 | 11.8800 | 5.3600 | True |
| E4_effb0_disease | efficientnet_b0 | 3×224×224 | 4.3590 | 4.0500 | 16.9200 | 16.9100 | 0.7700 | 32.7100 | 8.6700 | True |
| E5_mnv3L_mt_noC | mobilenet_v3_large | 3×224×224 | 3.3890 | 3.2290 | 13.1500 | 13.1300 | 0.4290 | 23.2200 | 6.0700 | True |

## [2026-09-24 14:56:57] Export

Files verified on disk in `/kaggle/working/agrifusion_runs/export/final`: ['ablation_table.csv', 'agrifusion_data.py', 'agrifusion_inference.py', 'agrifusion_model.py', 'app_streamlit.py', 'calibration.json', 'class_maps.json', 'model.onnx', 'model_card.md', 'model_meta.json', 'model_summary.csv', 'model_torchscript.pt', 'model_weights.pt', 'preprocess_config.json', 'research_log.md']; checks {'torchscript_max_abs_diff': 0.0, 'onnx_verification': 'onnxruntime not installed — file exported but not numerically verified'}

## [2026-09-24 14:56:57] Conclusions (auto-generated)

# AgriFusion Sentinel — run conclusions (auto-generated from recorded values)

- Data: 229,716 images kept of 240,480 readable; 114,943 leakage groups; 88 disease classes; 576 crop classes.
- Leakage findings: {'exact-duplicate files': 25096, 'exact dups spanning datasets': 0, 'exact dups with different raw labels': 2469, 'multi-image groups': 39880, 'groups spanning datasets': 126, 'groups with conflicting disease labels': 107, 'groups with conflicting crop labels': 34069, 'groups crossing ORIGINAL splits (leak in published split)': 4579}
- Multi-task supported: True; ContextFusion trained: False.
- Validation disease macro-F1 — E1 MNv3-L: 0.9476, E2 multi-task: 0.9507, E3 MNv3-S: 0.9327, E4 EffNet-B0: 0.9501.
- E2 − E1 (effect of adding the crop task, single seed): +0.0031 macro-F1.
- Selective fine-tuning vs frozen backbone (E1): 0.8504 → 0.9476.
- Calibration (E1, cross-fitted on val): ECE 0.1200 → 0.0071 with temperature scaling.
- Cross-dataset: {"A\u222aB \u2192 C crop": {"n": 6121, "accuracy": 0.344714915863421, "balanced_accuracy": 0.34431435165420027, "macro_f1": 0.3580121437116584, "weighted_f1": 0.3573952153406435, "top5_accuracy": 0.5603659532756086, "nll": 3.1792396728277335, "ece": 0.19952122260714308, "brier": 0.8372636300557917, "n_crops_evaluated": 22}, "E2 crop head by source (val)": [{"by": "dataset", "value": "A", "n": 11030, "accuracy": 0.9926563916591115, "macro_f1": 0.989510796304138}, {"by": "dataset", "value": "B", "n": 115, "accuracy": 0.5043478260869565, "macro_f1": 0.5148677248677248}, {"by": "dataset", "value":
- **Final model E1_mnv3L_disease** — TEST accuracy 0.9666, macro-F1 0.9354, balanced accuracy 0.9383, ECE 0.0085 (T=0.672).
- Experiments not completed: none (see ablation table for reasons).
