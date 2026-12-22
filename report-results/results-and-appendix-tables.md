# Results and Appendix A (paste-ready)

Source: frozen `metrics.csv` (seeds 841–843). Numbers are descriptive only; n = 3. No new experiments.

---

## 4. Results

Ranking is **static**: `selection_seconds` is computed once per (seed, scenario, method) and then reused for every audit budget in `metrics.csv`. Table 1 therefore reports that unique selection time (mean over seeds), not a sum across budgets. `fit_seconds` is the post-audit classifier refit and does vary by budget; we report the mean over seeds and budgets.

**Table 1.** Mean runtime by method and corruption mechanism.

| Scenario | Method | Selection (s, once) | Fit (s, mean) |
| :--- | :--- | ---: | ---: |
| asymmetric | student (ours) | 0.954 | 0.0038 |
| asymmetric | random | 0.000 | 0.0036 |
| asymmetric | uncertainty | 0.023 | 0.0036 |
| asymmetric | error_score | 0.023 | 0.0038 |
| asymmetric | student_quota_control | 0.954 | 0.0036 |
| boundary | student (ours) | 0.975 | 0.0037 |
| boundary | random | 0.000 | 0.0037 |
| boundary | uncertainty | 0.022 | 0.0037 |
| boundary | error_score | 0.022 | 0.0037 |
| boundary | student_quota_control | 0.975 | 0.0037 |

Student and `student_quota_control` share the same selection cost (~0.95–0.97 s) because both use the student ranking; random is essentially free; uncertainty / error_score sit near ~0.02 s. Fit time is ~0.004 s for every method.

**Table 2.** Mean paired balanced-accuracy improvement of student versus matched control (`student_quota_control`), in percentage points (Δ = student − control). Sample SD over seeds 841–843.

| Scenario | Budget | Mean Δ (pp) | SD |
| :--- | ---: | ---: | ---: |
| asymmetric | 0 | 0.000 | 0.000 |
| asymmetric | 25 | 0.754 | 0.423 |
| asymmetric | 50 | 0.872 | 0.693 |
| asymmetric | 100 | 1.010 | 0.524 |
| boundary | 0 | 0.000 | 0.000 |
| boundary | 25 | 0.121 | 0.439 |
| boundary | 50 | 0.200 | 0.420 |
| boundary | 100 | 0.873 | 0.874 |

For context, mean student − `error_score` BA gaps at positive budgets are smaller on asymmetric noise (0.23 / 0.48 / 0.55 pp at 25 / 50 / 100) and similar or slightly larger on boundary (0.23 / 0.28 / 1.06 pp). Per-seed cells are in Appendix A.

On both noise types, student selection costs about one second once, then fit is negligible; cheaper baselines spend almost nothing on ranking. Against the matched quota control, mean BA gains stay positive at every positive budget but are modest—about 0.75–1.01 pp under asymmetric noise and about 0.12–0.87 pp under boundary—with seed-to-seed SDs of similar size. With only three seeds and no formal test, these are descriptive gaps, not claims of significance.

---

## Appendix A. Individual seed results

All cells below are from the same frozen `metrics.csv`. Balanced accuracy, accuracy, and recall are shown as percent; wrong labels found are counts. Paired BA differences are percentage points (student − baseline).

### A.1 Full metrics (seeds 841–843)

| Seed | Scenario | Budget | Method | BA (%) | Acc. (%) | Recall₁ (%) | Wrong found |
| ---: | :--- | ---: | :--- | ---: | ---: | ---: | ---: |
| 841 | asymmetric | 0 | student (ours) | 86.30 | 82.15 | 92.03 | 0 |
| 841 | asymmetric | 0 | random | 86.30 | 82.15 | 92.03 | 0 |
| 841 | asymmetric | 0 | uncertainty | 86.30 | 82.15 | 92.03 | 0 |
| 841 | asymmetric | 0 | error_score | 86.30 | 82.15 | 92.03 | 0 |
| 841 | asymmetric | 0 | student_quota_control | 86.30 | 82.15 | 92.03 | 0 |
| 841 | asymmetric | 25 | student (ours) | 86.73 | 84.20 | 90.22 | 22 |
| 841 | asymmetric | 25 | random | 86.36 | 82.25 | 92.03 | 2 |
| 841 | asymmetric | 25 | uncertainty | 86.33 | 82.20 | 92.03 | 3 |
| 841 | asymmetric | 25 | error_score | 87.28 | 83.85 | 92.03 | 24 |
| 841 | asymmetric | 25 | student_quota_control | 86.44 | 82.40 | 92.03 | 4 |
| 841 | asymmetric | 50 | student (ours) | 86.79 | 85.35 | 88.77 | 41 |
| 841 | asymmetric | 50 | random | 86.36 | 82.25 | 92.03 | 2 |
| 841 | asymmetric | 50 | uncertainty | 86.33 | 82.20 | 92.03 | 3 |
| 841 | asymmetric | 50 | error_score | 87.21 | 84.50 | 90.94 | 43 |
| 841 | asymmetric | 50 | student_quota_control | 86.65 | 82.75 | 92.03 | 6 |
| 841 | asymmetric | 100 | student (ours) | 87.16 | 86.25 | 88.41 | 76 |
| 841 | asymmetric | 100 | random | 86.47 | 82.45 | 92.03 | 6 |
| 841 | asymmetric | 100 | uncertainty | 86.41 | 82.35 | 92.03 | 8 |
| 841 | asymmetric | 100 | error_score | 87.54 | 85.60 | 90.22 | 74 |
| 841 | asymmetric | 100 | student_quota_control | 86.70 | 82.85 | 92.03 | 7 |
| 841 | boundary | 0 | student (ours) | 84.29 | 77.90 | 93.12 | 0 |
| 841 | boundary | 0 | random | 84.29 | 77.90 | 93.12 | 0 |
| 841 | boundary | 0 | uncertainty | 84.29 | 77.90 | 93.12 | 0 |
| 841 | boundary | 0 | error_score | 84.29 | 77.90 | 93.12 | 0 |
| 841 | boundary | 0 | student_quota_control | 84.29 | 77.90 | 93.12 | 0 |
| 841 | boundary | 25 | student (ours) | 84.12 | 78.65 | 91.67 | 22 |
| 841 | boundary | 25 | random | 84.11 | 77.85 | 92.75 | 2 |
| 841 | boundary | 25 | uncertainty | 84.29 | 77.90 | 93.12 | 2 |
| 841 | boundary | 25 | error_score | 84.01 | 77.95 | 92.39 | 10 |
| 841 | boundary | 25 | student_quota_control | 84.34 | 78.25 | 92.75 | 13 |
| 841 | boundary | 50 | student (ours) | 84.16 | 79.25 | 90.94 | 41 |
| 841 | boundary | 50 | random | 84.26 | 77.85 | 93.12 | 6 |
| 841 | boundary | 50 | uncertainty | 84.41 | 78.10 | 93.12 | 7 |
| 841 | boundary | 50 | error_score | 84.19 | 78.25 | 92.39 | 21 |
| 841 | boundary | 50 | student_quota_control | 84.43 | 78.40 | 92.75 | 19 |
| 841 | boundary | 100 | student (ours) | 84.57 | 80.75 | 89.86 | 76 |
| 841 | boundary | 100 | random | 84.67 | 78.30 | 93.48 | 15 |
| 841 | boundary | 100 | uncertainty | 84.37 | 78.30 | 92.75 | 15 |
| 841 | boundary | 100 | error_score | 84.12 | 78.40 | 92.03 | 35 |
| 841 | boundary | 100 | student_quota_control | 84.48 | 78.75 | 92.39 | 35 |
| 842 | asymmetric | 0 | student (ours) | 85.19 | 82.70 | 88.82 | 0 |
| 842 | asymmetric | 0 | random | 85.19 | 82.70 | 88.82 | 0 |
| 842 | asymmetric | 0 | uncertainty | 85.19 | 82.70 | 88.82 | 0 |
| 842 | asymmetric | 0 | error_score | 85.19 | 82.70 | 88.82 | 0 |
| 842 | asymmetric | 0 | student_quota_control | 85.19 | 82.70 | 88.82 | 0 |
| 842 | asymmetric | 25 | student (ours) | 86.18 | 85.25 | 87.54 | 24 |
| 842 | asymmetric | 25 | random | 85.19 | 82.70 | 88.82 | 2 |
| 842 | asymmetric | 25 | uncertainty | 85.47 | 82.95 | 89.14 | 3 |
| 842 | asymmetric | 25 | error_score | 85.53 | 84.15 | 87.54 | 22 |
| 842 | asymmetric | 25 | student_quota_control | 85.08 | 82.95 | 88.18 | 6 |
| 842 | asymmetric | 50 | student (ours) | 86.67 | 86.30 | 87.22 | 43 |
| 842 | asymmetric | 50 | random | 85.28 | 82.85 | 88.82 | 6 |
| 842 | asymmetric | 50 | uncertainty | 85.39 | 83.25 | 88.50 | 6 |
| 842 | asymmetric | 50 | error_score | 85.92 | 84.80 | 87.54 | 40 |
| 842 | asymmetric | 50 | student_quota_control | 85.71 | 83.80 | 88.50 | 14 |
| 842 | asymmetric | 100 | student (ours) | 86.42 | 87.85 | 84.35 | 78 |
| 842 | asymmetric | 100 | random | 85.28 | 82.85 | 88.82 | 9 |
| 842 | asymmetric | 100 | uncertainty | 85.48 | 83.40 | 88.50 | 8 |
| 842 | asymmetric | 100 | error_score | 85.78 | 85.45 | 86.26 | 66 |
| 842 | asymmetric | 100 | student_quota_control | 85.33 | 83.60 | 87.86 | 17 |
| 842 | boundary | 0 | student (ours) | 83.63 | 77.65 | 92.33 | 0 |
| 842 | boundary | 0 | random | 83.63 | 77.65 | 92.33 | 0 |
| 842 | boundary | 0 | uncertainty | 83.63 | 77.65 | 92.33 | 0 |
| 842 | boundary | 0 | error_score | 83.63 | 77.65 | 92.33 | 0 |
| 842 | boundary | 0 | student_quota_control | 83.63 | 77.65 | 92.33 | 0 |
| 842 | boundary | 25 | student (ours) | 84.26 | 78.50 | 92.65 | 23 |
| 842 | boundary | 25 | random | 83.63 | 77.65 | 92.33 | 3 |
| 842 | boundary | 25 | uncertainty | 83.69 | 77.75 | 92.33 | 5 |
| 842 | boundary | 25 | error_score | 83.82 | 77.75 | 92.65 | 9 |
| 842 | boundary | 25 | student_quota_control | 83.65 | 77.90 | 92.01 | 6 |
| 842 | boundary | 50 | student (ours) | 84.46 | 79.05 | 92.33 | 45 |
| 842 | boundary | 50 | random | 83.53 | 77.70 | 92.01 | 6 |
| 842 | boundary | 50 | uncertainty | 83.94 | 77.95 | 92.65 | 13 |
| 842 | boundary | 50 | error_score | 84.22 | 78.20 | 92.97 | 16 |
| 842 | boundary | 50 | student_quota_control | 83.91 | 78.35 | 92.01 | 23 |
| 842 | boundary | 100 | student (ours) | 85.87 | 81.65 | 92.01 | 88 |
| 842 | boundary | 100 | random | 83.87 | 78.05 | 92.33 | 12 |
| 842 | boundary | 100 | uncertainty | 84.42 | 78.55 | 92.97 | 30 |
| 842 | boundary | 100 | error_score | 84.27 | 78.30 | 92.97 | 27 |
| 842 | boundary | 100 | student_quota_control | 84.05 | 78.80 | 91.69 | 51 |
| 843 | asymmetric | 0 | student (ours) | 84.94 | 81.90 | 89.20 | 0 |
| 843 | asymmetric | 0 | random | 84.94 | 81.90 | 89.20 | 0 |
| 843 | asymmetric | 0 | uncertainty | 84.94 | 81.90 | 89.20 | 0 |
| 843 | asymmetric | 0 | error_score | 84.94 | 81.90 | 89.20 | 0 |
| 843 | asymmetric | 0 | student_quota_control | 84.94 | 81.90 | 89.20 | 0 |
| 843 | asymmetric | 25 | student (ours) | 86.19 | 84.05 | 89.20 | 24 |
| 843 | asymmetric | 25 | random | 85.02 | 81.80 | 89.55 | 1 |
| 843 | asymmetric | 25 | uncertainty | 85.05 | 81.85 | 89.55 | 3 |
| 843 | asymmetric | 25 | error_score | 85.61 | 83.30 | 88.85 | 24 |
| 843 | asymmetric | 25 | student_quota_control | 85.32 | 82.55 | 89.20 | 6 |
| 843 | asymmetric | 50 | student (ours) | 86.66 | 85.10 | 88.85 | 42 |
| 843 | asymmetric | 50 | random | 85.00 | 82.00 | 89.20 | 2 |
| 843 | asymmetric | 50 | uncertainty | 85.00 | 82.00 | 89.20 | 6 |
| 843 | asymmetric | 50 | error_score | 85.55 | 83.70 | 88.15 | 46 |
| 843 | asymmetric | 50 | student_quota_control | 85.14 | 82.75 | 88.50 | 12 |
| 843 | asymmetric | 100 | student (ours) | 87.07 | 86.05 | 88.50 | 80 |
| 843 | asymmetric | 100 | random | 85.34 | 82.10 | 89.90 | 8 |
| 843 | asymmetric | 100 | uncertainty | 84.85 | 82.00 | 88.85 | 10 |
| 843 | asymmetric | 100 | error_score | 85.67 | 84.65 | 87.11 | 81 |
| 843 | asymmetric | 100 | student_quota_control | 85.58 | 83.00 | 89.20 | 16 |
| 843 | boundary | 0 | student (ours) | 83.99 | 77.55 | 93.03 | 0 |
| 843 | boundary | 0 | random | 83.99 | 77.55 | 93.03 | 0 |
| 843 | boundary | 0 | uncertainty | 83.99 | 77.55 | 93.03 | 0 |
| 843 | boundary | 0 | error_score | 83.99 | 77.55 | 93.03 | 0 |
| 843 | boundary | 0 | student_quota_control | 83.99 | 77.55 | 93.03 | 0 |
| 843 | boundary | 25 | student (ours) | 84.08 | 78.20 | 92.33 | 23 |
| 843 | boundary | 25 | random | 83.99 | 77.55 | 93.03 | 5 |
| 843 | boundary | 25 | uncertainty | 83.96 | 77.50 | 93.03 | 6 |
| 843 | boundary | 25 | error_score | 83.94 | 77.70 | 92.68 | 12 |
| 843 | boundary | 25 | student_quota_control | 84.11 | 77.75 | 93.03 | 13 |
| 843 | boundary | 50 | student (ours) | 84.64 | 79.40 | 91.99 | 43 |
| 843 | boundary | 50 | random | 84.14 | 77.80 | 93.03 | 10 |
| 843 | boundary | 50 | uncertainty | 84.14 | 77.80 | 93.03 | 11 |
| 843 | boundary | 50 | error_score | 84.02 | 77.85 | 92.68 | 19 |
| 843 | boundary | 50 | student_quota_control | 84.31 | 78.10 | 93.03 | 15 |
| 843 | boundary | 100 | student (ours) | 85.08 | 81.15 | 90.59 | 82 |
| 843 | boundary | 100 | random | 83.97 | 77.75 | 92.68 | 20 |
| 843 | boundary | 100 | uncertainty | 84.46 | 78.60 | 92.68 | 21 |
| 843 | boundary | 100 | error_score | 83.94 | 77.70 | 92.68 | 35 |
| 843 | boundary | 100 | student_quota_control | 84.38 | 78.70 | 92.33 | 41 |

### A.2 Per-seed paired BA differences (percentage points)

| Scenario | Budget | Contrast | Δ841 | Δ842 | Δ843 | Mean Δ | SD |
| :--- | ---: | :--- | ---: | ---: | ---: | ---: | ---: |
| asymmetric | 0 | student − student_quota_control | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| asymmetric | 0 | student − error_score | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| asymmetric | 25 | student − student_quota_control | 0.283 | 1.103 | 0.876 | 0.754 | 0.423 |
| asymmetric | 25 | student − error_score | −0.558 | 0.652 | 0.583 | 0.226 | 0.679 |
| asymmetric | 50 | student − student_quota_control | 0.139 | 0.961 | 1.517 | 0.872 | 0.693 |
| asymmetric | 50 | student − error_score | −0.420 | 0.759 | 1.107 | 0.482 | 0.800 |
| asymmetric | 100 | student − student_quota_control | 0.451 | 1.088 | 1.490 | 1.010 | 0.524 |
| asymmetric | 100 | student − error_score | −0.384 | 0.642 | 1.397 | 0.552 | 0.894 |
| boundary | 0 | student − student_quota_control | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| boundary | 0 | student − error_score | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| boundary | 25 | student − student_quota_control | −0.224 | 0.616 | −0.027 | 0.121 | 0.439 |
| boundary | 25 | student − error_score | 0.102 | 0.445 | 0.147 | 0.231 | 0.186 |
| boundary | 50 | student − student_quota_control | −0.268 | 0.545 | 0.324 | 0.200 | 0.420 |
| boundary | 50 | student − error_score | −0.029 | 0.244 | 0.615 | 0.277 | 0.323 |
| boundary | 100 | student − student_quota_control | 0.095 | 1.819 | 0.705 | 0.873 | 0.874 |
| boundary | 100 | student − error_score | 0.450 | 1.595 | 1.144 | 1.063 | 0.577 |

### A.3 Per-seed selection times (static ranking; identical across budgets)

| Seed | Scenario | Method | Selection (s) | Fit mean (s) |
| ---: | :--- | :--- | ---: | ---: |
| 841 | asymmetric | student (ours) | 0.969 | 0.0038 |
| 842 | asymmetric | student (ours) | 0.941 | 0.0038 |
| 843 | asymmetric | student (ours) | 0.953 | 0.0038 |
| 841 | asymmetric | random | 0.000 | 0.0037 |
| 842 | asymmetric | random | 0.000 | 0.0035 |
| 843 | asymmetric | random | 0.000 | 0.0035 |
| 841 | asymmetric | uncertainty | 0.027 | 0.0036 |
| 842 | asymmetric | uncertainty | 0.022 | 0.0035 |
| 843 | asymmetric | uncertainty | 0.021 | 0.0036 |
| 841 | asymmetric | error_score | 0.027 | 0.0038 |
| 842 | asymmetric | error_score | 0.022 | 0.0038 |
| 843 | asymmetric | error_score | 0.021 | 0.0038 |
| 841 | asymmetric | student_quota_control | 0.969 | 0.0037 |
| 842 | asymmetric | student_quota_control | 0.941 | 0.0035 |
| 843 | asymmetric | student_quota_control | 0.953 | 0.0036 |
| 841 | boundary | student (ours) | 0.969 | 0.0037 |
| 842 | boundary | student (ours) | 0.984 | 0.0038 |
| 843 | boundary | student (ours) | 0.971 | 0.0037 |
| 841 | boundary | random | 0.000 | 0.0036 |
| 842 | boundary | random | 0.000 | 0.0037 |
| 843 | boundary | random | 0.000 | 0.0037 |
| 841 | boundary | uncertainty | 0.022 | 0.0036 |
| 842 | boundary | uncertainty | 0.023 | 0.0037 |
| 843 | boundary | uncertainty | 0.022 | 0.0037 |
| 841 | boundary | error_score | 0.022 | 0.0037 |
| 842 | boundary | error_score | 0.023 | 0.0037 |
| 843 | boundary | error_score | 0.022 | 0.0038 |
| 841 | boundary | student_quota_control | 0.969 | 0.0036 |
| 842 | boundary | student_quota_control | 0.984 | 0.0037 |
| 843 | boundary | student_quota_control | 0.971 | 0.0037 |
