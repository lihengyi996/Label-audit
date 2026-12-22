# Findings summary (balanced accuracy)

Source: `STAT841_Projects_Fall2026_v2/results/project1_hengyi_twostage_test/metrics.csv` on branch `hengyi-ev-rank`. All numbers below are **balanced accuracy (BA)** unless noted. n = 3 seeds; differences are descriptive only.

## What the BA numbers say

- Among the five focus methods, student is sole-best on mean BA in **6/6** positive-budget cells (asymmetric/boundary × 25/50/100); ties=0, not-best=0.
- Absolute BA gains over `error_score` are modest: roughly **+0.2 to +0.6** points on asymmetric noise and **+0.2 to +1.1** on boundary (largest at boundary@100).
- Gains over `student_quota_control` are also positive at every positive budget, but typically under **~1** BA point; the quota match already captures some of the observed-class audit composition.
- Minority recall (`recall_1`) for student **falls** as budget grows (asymmetric ~90.0% → ~87.1%; boundary ~92.8% → ~90.8%), while random/uncertainty stay flatter. Wrong-labels-found still strongly favors student on boundary.
- Ordinary **accuracy** gaps vs `error_score` are larger than BA gaps (e.g. boundary@100: about **+3.0** accuracy points vs about **+1.1** BA points). Drafts that lead with accuracy overstate the balanced-accuracy story.
- Per-seed BA is **mixed** vs `error_score` on asymmetric noise (seed 841 negative at all positive budgets); do not claim a universal per-seed BA win.

## Claims in existing drafts that need to change

Checked against: `docs/section-4-results.md`, `docs/section-4-results-short.md`, `docs/section-5-discussion.md`, `docs/hengyi-two-stage-method-results.md`, `docs/abstract-draft.md`.

1. **Primary metric framing (`section-4-results.md`, `section-4-results-short.md`, `section-5-discussion.md`, `abstract-draft.md`).** These drafts lead with ordinary **accuracy** as the main success claim ("highest accuracy at every positive budget", "answer is yes for accuracy"). For the course/report primary metric, rewrite around **balanced accuracy**. Accuracy can stay as a secondary table, but BA should be Table 1 and the abstract metric list should put BA first (the abstract currently lists accuracy before minority recall and omits BA).
2. **Magnitude language (`section-4-results*.md`, `section-5-discussion.md`).** Phrases like “the gap is larger” / “accuracy rises more clearly” on boundary are true for accuracy and wrong-found, but BA gains remain small in absolute terms (max mean student−error_score ≈ **+1.06** BA points at boundary@100). Tone down “large gap” wording when speaking about classifier quality under BA.
3. **Per-seed “higher on every seed” claim (`section-4-results.md` Table 4 narrative).** The draft says our ranking has higher **test accuracy** than error_score and quota on every seed. That statement must **not** be copied to BA: on asymmetric noise, seed **841** has **negative** student−error_score BA diffs at budgets 25/50/100 (about −0.56, −0.42, −0.38 points). Mean BA still favors student because seeds 842–843 are positive, but the per-seed pattern is mixed. Prefer the paired BA table (`paired_ba_differences.md`) and do not claim statistical significance (n = 3).
4. **Quota-control identity.** Drafts correctly use the matched control as `student_quota_control` in the coding note; keep that label in all BA tables. Do **not** substitute `error_score_quota_control`.
5. **`hengyi-two-stage-method-results.md` is mostly aligned on BA** (it already reports BA tables and H−Err BA cells). Keep those BA numbers; they match this CSV. Still soften any residual language that treats accuracy gaps as the same size as BA gaps when summarizing for the graded report.
6. **Abstract metric list (`abstract-draft.md`).** Add balanced accuracy explicitly; do not imply the evaluation is accuracy-led.

## Compact BA reference (mean %, seeds 841–843)

| Scenario | Budget | student | random | uncertainty | error_score | quota |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| asymmetric | 0 | 85.48 | 85.48 | 85.48 | 85.48 | 85.48 |
| asymmetric | 25 | 86.37 | 85.52 | 85.62 | 86.14 | 85.61 |
| asymmetric | 50 | 86.71 | 85.54 | 85.57 | 86.22 | 85.83 |
| asymmetric | 100 | 86.88 | 85.70 | 85.58 | 86.33 | 85.87 |
| boundary | 0 | 83.97 | 83.97 | 83.97 | 83.97 | 83.97 |
| boundary | 25 | 84.15 | 83.91 | 83.98 | 83.92 | 84.03 |
| boundary | 50 | 84.42 | 83.98 | 84.16 | 84.14 | 84.22 |
| boundary | 100 | 85.17 | 84.17 | 84.42 | 84.11 | 84.30 |

## Mean paired BA differences (percentage points)

| Scenario | Budget | Contrast | Mean Δ | SD |
| :--- | ---: | ---: | ---: | ---: |
| asymmetric | 25 | student − error_score | 0.226 | 0.679 |
| asymmetric | 25 | student − student_quota_control | 0.754 | 0.423 |
| asymmetric | 50 | student − error_score | 0.482 | 0.800 |
| asymmetric | 50 | student − student_quota_control | 0.872 | 0.693 |
| asymmetric | 100 | student − error_score | 0.552 | 0.894 |
| asymmetric | 100 | student − student_quota_control | 1.010 | 0.524 |
| boundary | 25 | student − error_score | 0.231 | 0.186 |
| boundary | 25 | student − student_quota_control | 0.121 | 0.439 |
| boundary | 50 | student − error_score | 0.277 | 0.323 |
| boundary | 50 | student − student_quota_control | 0.200 | 0.420 |
| boundary | 100 | student − error_score | 1.063 | 0.577 |
| boundary | 100 | student − student_quota_control | 0.873 | 0.874 |

