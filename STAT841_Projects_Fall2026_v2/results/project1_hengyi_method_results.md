# Hengyi two-stage ranking — method and results

**Project:** STAT 841 / CM 763 Topic 1 — Label Auditing  
**Author method:** Hengyi Li  
**Branch / PR:** [`hengyi-ev-rank`](https://github.com/lihengyi996/Label-audit/tree/hengyi-ev-rank) · [PR #1](https://github.com/lihengyi996/Label-audit/pull/1)  
**Repo mirrors:** `STAT841_Projects_Fall2026_v2/results/project1_flip_refit_compare_{development,test}.{md,csv}`

---

## 1. Question

Under a small expert review budget, which training labels should we correct so that a **fixed** class-weighted logistic learner improves on clean evaluation data?

Finding more wrong labels is not enough: corrections that barely move the decision boundary can raise “wrong-found” while balanced accuracy stays flat. The ranking therefore needs both a **mislabel likelihood** and a **correction-value** estimate.

---

## 2. Method (interpretable two-stage ranking)

Active entrypoint: `project1_label_audit/student.py` → `rank(...)`.

### Formula

1. **Stage A — likelihood of a wrong label**

   \[
   a_i = \hat P(\mathrm{wrong}_i)
   \]

   Start from the runner’s 5-fold OOF logistic probability \(p_{\mathrm{oof},i}=\hat P(y=1\mid x_i)\). Platt-calibrate \(P(y=1\mid x)\) on the **clean validation** set only (no train oracle), then convert class-conditionally:

   - if \(y_i^{\mathrm{obs}}=1\): \(a_i=1-p_{\mathrm{cal},i}\)
   - if \(y_i^{\mathrm{obs}}=0\): \(a_i=p_{\mathrm{cal},i}\)

2. **Shortlist**

   \[
   S = \mathrm{top\text{-}K}(a),\qquad K=200
   \]

   Only these candidates receive an expensive Stage-B score.

3. **Stage B — estimated value of flipping \(i\)**

   For each \(i\in S\), flip the observed label, refit the course `StandardScaler` + class-weighted LR, and measure **class-weighted validation log-loss reduction**:

   \[
   \Delta\hat U_i
   = L_{\mathrm{val}}(\mathrm{base}) - L_{\mathrm{val}}(\mathrm{flip}\,i)
   \]

   with inverse-frequency sample weights on the 200 clean validation labels (equal total mass per class). Positive \(\Delta\hat U_i\) means the flip is estimated to help the weighted validation likelihood.

   Fallback only (if exact LOO refits fail): Newton-step soft validation balanced-accuracy gain. **Not used:** hard validation BA as the Stage-B objective; Kai’s soft-BA × ensemble product.

4. **Final static order**

   \[
   \mathrm{order}
   = \mathrm{argsort}_{\downarrow}(\{\Delta\hat U_i:i\in S\})
   \;\Vert\;
   \mathrm{argsort}_{\downarrow}(\{a_j:j\notin S\})
   \]

   Shortlist first by Stage B; remaining points by Stage A (unscored Stage-B utility treated as zero for ordering).

This is deliberately **not** a single product score \(\hat P(\mathrm{wrong})\times\Delta\hat U\). Likelihood and value stay separate stages so the top of the audit list is reordered by estimated correction value among likely errors.

### Pseudocode

```
a ← calibrated_P_wrong(y_obs, p_oof, X_val, y_val)   # Stage A
S ← top_K(a, K=200)
for i in S:
    ΔU[i] ← L_val(base) − L_val(flip i → refit LR)   # Stage B
order ← argsort_desc(ΔU on S) || argsort_desc(a on complement)
return order
```

### Worked intuition

- High \(a_i\), low \(\Delta\hat U_i\): looks wrong, but flipping barely changes validation loss → later in the shortlist.
- Moderate \(a_i\), high \(\Delta\hat U_i\): less “obviously” wrong, but the flip moves the boundary where it matters → earlier audit.
- Points outside the shortlist never get Stage B; they fill the tail by Stage A only.

---

## 3. Why this is distinct from Kai and Caleb

| | **Hengyi (this work)** | **Kai** | **Caleb** |
|---|---|---|---|
| Wrong-label signal | Calibrated OOF \(\hat P(\mathrm{wrong})\) (Stage A) | Ensemble OOF **disagreement** (logistic / RBF-SVM / kNN on first 2 features) | Raw OOF \(\hat P(\mathrm{wrong})\) (no Platt) |
| Correction value | Exact LOO **weighted val log-loss Δ** on shortlist | Approximate **soft BA** via Newton influence | Exact LOO **weighted val log-loss Δ** on top-200 |
| Combination | **Two-stage:** shortlist by A, reorder by B (no product) | **Product** disagreement × soft-BA gain | **Product** \(p_{\mathrm{err}}\times\max(0,\Delta L)\) |
| Scope of expensive Δ | Only Stage-A shortlist (\(K=200\)) | All training points (influence approx) | Top-200 by \(p_{\mathrm{err}}\), then product |

Shared ingredients with teammates (OOF probs, validation-only scoring, LOO log-loss with Caleb) are intentional; the **interpretability claim** is the staged separation of “likely wrong” vs “worth correcting,” not a new loss formula alone.

---

## 4. Protocol

- Seeds: **841, 842, 843**
- Scenarios: **asymmetric**, **boundary**
- Budgets: **0 / 25 / 50 / 100**
- Learner: course `StandardScaler` + class-weighted LR
- Ranking inputs: noisy train labels, clean validation, OOF probs (never train oracle)
- **Development** (`--split development`): metrics on clean **validation**
- **Test** (`--split test`): metrics on held-out clean **test** (ranking still uses validation only; settings frozen after development)
- Comparators: runner `error_score` (+ quota control), archived Kai (`baselines/kai/`), archived Caleb (`baselines/caleb/`)

Primary metrics: balanced accuracy (BA), minority recall (`recall_1`), wrong labels found, and **accuracy**.

---

## 5. Development results (mean over 3 seeds)

Eval on clean validation. Stage B = weighted val log-loss Δ.

### Balanced accuracy / minority recall / wrong-found

| Scenario | Bud | Hengyi BA% | MinR% | Wrong | Err BA% | Wrong | Kai BA% | Wrong | Caleb BA% | Wrong | H−Err |
|----------|----:|-----------:|------:|------:|--------:|------:|---------:|------:|----------:|------:|------:|
| asymmetric | 0 | 83.79 | 86.37 | 0.0 | 83.79 | 0.0 | 83.79 | 0.0 | 83.79 | 0.0 | +0.00 |
| asymmetric | 25 | 84.10 | 83.46 | 23.3 | 83.52 | 23.3 | 83.55 | 23.0 | 84.11 | 23.3 | +0.58 |
| asymmetric | 50 | 84.54 | 82.34 | 42.0 | 83.36 | 43.0 | 84.74 | 45.3 | 84.69 | 42.0 | +1.18 |
| asymmetric | 100 | 84.58 | 81.23 | 78.0 | 83.95 | 73.7 | 84.46 | 81.3 | 85.49 | 72.7 | +0.63 |
| boundary | 0 | 82.86 | 88.30 | 0.0 | 82.86 | 0.0 | 82.86 | 0.0 | 82.86 | 0.0 | +0.00 |
| boundary | 25 | 84.30 | 90.39 | 22.7 | 82.40 | 10.3 | 83.16 | 18.7 | 83.75 | 18.0 | +1.90 |
| boundary | 50 | 84.45 | 89.49 | 43.0 | 82.30 | 18.7 | 83.40 | 32.0 | 83.75 | 25.3 | +2.15 |
| boundary | 100 | 84.18 | 86.58 | 82.0 | 82.59 | 32.3 | 83.50 | 58.0 | 83.39 | 40.3 | +1.59 |

### Accuracy (%)

| Scenario | Bud | Hengyi Acc% | Err Acc% | Kai Acc% | Caleb Acc% | H−Err Acc |
|----------|----:|------------:|---------:|---------:|-----------:|----------:|
| asymmetric | 0 | 82.00 | 82.00 | 82.00 | 82.00 | +0.00 |
| asymmetric | 25 | 84.50 | 83.33 | 84.17 | 84.50 | +1.17 |
| asymmetric | 50 | 86.00 | 83.83 | 86.17 | 85.50 | +2.17 |
| asymmetric | 100 | 86.83 | 84.83 | 87.83 | 86.83 | +2.00 |
| boundary | 0 | 79.17 | 79.17 | 79.17 | 79.17 | +0.00 |
| boundary | 25 | 80.17 | 79.17 | 79.67 | 79.83 | +1.00 |
| boundary | 50 | 81.00 | 79.00 | 79.83 | 79.83 | +2.00 |
| boundary | 100 | 82.50 | 79.50 | 80.83 | 79.83 | +3.00 |

**Development takeaways**

- Hengyi BA beats `error_score` at **every** positive budget (6/6).
- Strongest gains vs error on **boundary** (up to **+2.15** BA @50); wrong-found is much higher than error_score on boundary, and here it **does** translate into BA.
- Trails Caleb most on **asymmetric@100** (−0.91 BA); leads Caleb on all boundary cells.
- Accuracy mirrors the BA story vs error_score; Kai sometimes edges accuracy on asymmetric@50–100.

---

## 6. Test results (mean over 3 seeds)

Eval on held-out clean test. Same frozen ranking code.

### Balanced accuracy / minority recall / wrong-found

| Scenario | Bud | Hengyi BA% | MinR% | Wrong | Err BA% | Wrong | Kai BA% | Wrong | Caleb BA% | Wrong | H−Err |
|----------|----:|-----------:|------:|------:|--------:|------:|---------:|------:|----------:|------:|------:|
| asymmetric | 0 | 85.48 | 90.02 | 0.0 | 85.48 | 0.0 | 85.48 | 0.0 | 85.48 | 0.0 | +0.00 |
| asymmetric | 25 | 86.37 | 88.99 | 23.3 | 86.14 | 23.3 | 86.34 | 23.0 | 86.26 | 23.3 | +0.23 |
| asymmetric | 50 | 86.71 | 88.28 | 42.0 | 86.22 | 43.0 | 86.77 | 45.3 | 86.48 | 42.0 | +0.49 |
| asymmetric | 100 | 86.88 | 87.08 | 78.0 | 86.33 | 73.7 | 87.14 | 81.3 | 86.77 | 72.7 | +0.55 |
| boundary | 0 | 83.97 | 92.83 | 0.0 | 83.97 | 0.0 | 83.97 | 0.0 | 83.97 | 0.0 | +0.00 |
| boundary | 25 | 84.15 | 92.22 | 22.7 | 83.92 | 10.3 | 84.20 | 18.7 | 84.38 | 18.0 | +0.23 |
| boundary | 50 | 84.42 | 91.75 | 43.0 | 84.14 | 18.7 | 84.31 | 32.0 | 84.33 | 25.3 | +0.28 |
| boundary | 100 | 85.17 | 90.82 | 82.0 | 84.11 | 32.3 | 84.73 | 58.0 | 84.32 | 40.3 | +1.06 |

### Accuracy (%)

| Scenario | Bud | Hengyi Acc% | Err Acc% | Kai Acc% | Caleb Acc% | H−Err Acc |
|----------|----:|------------:|---------:|---------:|-----------:|----------:|
| asymmetric | 0 | 82.25 | 82.25 | 82.25 | 82.25 | +0.00 |
| asymmetric | 25 | 84.50 | 83.77 | 84.70 | 84.32 | +0.73 |
| asymmetric | 50 | 85.58 | 84.33 | 86.00 | 85.12 | +1.25 |
| asymmetric | 100 | 86.72 | 85.23 | 87.57 | 85.98 | +1.49 |
| boundary | 0 | 77.70 | 77.70 | 77.70 | 77.70 | +0.00 |
| boundary | 25 | 78.45 | 77.80 | 78.37 | 78.50 | +0.65 |
| boundary | 50 | 79.23 | 78.10 | 78.95 | 78.67 | +1.13 |
| boundary | 100 | 81.18 | 78.13 | 80.00 | 78.88 | +3.05 |

**Test takeaways**

- Hengyi BA again beats `error_score` at **every** positive budget (6/6); largest H−Err cell **boundary@100** (+1.06 BA, +3.05 Acc).
- vs Caleb: wins **5/6** positive BA cells (only trails **boundary@25**, −0.23).
- vs Kai: mixed (3/6 BA); Kai still finds more wrong labels on asymmetric@50–100 and slightly higher BA there.
- Minority recall stays high on test (asymmetric MinR ≥ 87%; boundary ≥ 90%) while still improving BA — the Stage-B log-loss objective did not recreate the earlier hard-BA Stage-B minority collapse on development.

---

## 7. Answer to the project question

**Yes — with caveats.** A rule that uses both mislabel probability (Stage A) and estimated correction value (Stage B weighted val log-loss Δ) improves the fixed learner over likelihood-only `error_score` on development and on the held-out test split, especially under **boundary** noise where many high-value flips are not the ones error_score prioritizes.

Value ≠ count remains visible: on boundary, Hengyi finds far more wrong labels than error_score, and BA/accuracy rise; on asymmetric, wrong-found is similar to error_score/Caleb while BA gains are smaller. Teammate product scores (Kai/Caleb) remain competitive on some asymmetric cells — two-stage ranking is the clearest win where “likely wrong” and “worth correcting” disagree most (boundary).

---

## 8. Code and artifact index

| Item | Path |
|------|------|
| Ranking + formula docs | `STAT841_Projects_Fall2026_v2/project1_label_audit/{student,mislabel_prob,influence,README}.py/md` |
| Dev compare | `.../results/project1_flip_refit_compare_development.{md,csv}` |
| Test compare | `.../results/project1_flip_refit_compare_test.{md,csv}` |
| Per-method metrics | `.../results/project1_{hengyi_twostage,kai_baseline,caleb_baseline}_{development,test}/` |
| Teammate archives | `baselines/kai/`, `baselines/caleb/` |
