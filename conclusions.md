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