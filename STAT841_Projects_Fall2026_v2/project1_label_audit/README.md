# Project 1 — Hengyi two-stage audit ranking

Active entrypoint: `student.py` (`rank`).

## Formula

1. **Stage A** — \(a_i=\hat P(\mathrm{wrong}_i)\): OOF logistic mislabel probability, Platt-calibrated on the **clean validation** set only (class-conditional: \(y=1\Rightarrow 1-p_{\mathrm{cal}}\), else \(p_{\mathrm{cal}}\)). No train oracle.
2. **Shortlist** — top **`SHORTLIST_K = 200`** indices by Stage A.
3. **Stage B** — for the shortlist only, \(u_i=\Delta\hat U_i\): LOO-style flip → refit course LR → change in **hard validation balanced accuracy** (minority-aware via BA). Not Kai soft-BA×ensemble.
4. **Final order** — shortlist sorted by Stage B (desc), then remaining points sorted by Stage A (desc). Tail has no Stage-B score (treated as unscored / zero utility for ordering purposes).

This replaces the earlier single product \(\hat P(\mathrm{wrong})\times\Delta\hat U\).

Teammate archives under `baselines/kai/` and `baselines/caleb/` are untouched comparison snapshots.
