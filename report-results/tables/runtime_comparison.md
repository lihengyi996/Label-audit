# Runtime comparison

Ranking is **static**: `selection_seconds` is computed once per (seed, scenario, method) and repeated across budgets in `metrics.csv`. The table below reports that unique selection time (mean over seeds), not a sum across budgets. `fit_seconds` is the classifier refit after auditing and does vary by budget; we report the mean over seeds and budgets.

## Summary (mean over seeds)

| Scenario | Method | Selection (s, once) | Fit (s, mean) |
| :--- | ---: | ---: | ---: |
| asymmetric | student (ours) | 0.9543 | 0.0038 |
| asymmetric | random | 0.0000 | 0.0036 |
| asymmetric | uncertainty | 0.0232 | 0.0036 |
| asymmetric | error_score | 0.0232 | 0.0038 |
| asymmetric | student_quota_control | 0.9543 | 0.0036 |
| boundary | student (ours) | 0.9746 | 0.0037 |
| boundary | random | 0.0000 | 0.0037 |
| boundary | uncertainty | 0.0222 | 0.0037 |
| boundary | error_score | 0.0222 | 0.0037 |
| boundary | student_quota_control | 0.9746 | 0.0037 |

## Per-seed selection times

| Seed | Scenario | Method | Selection (s) | Fit mean (s) | Note |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 841 | asymmetric | student (ours) | 0.9690 | 0.0038 | same across budgets 0/25/50/100 |
| 842 | asymmetric | student (ours) | 0.9411 | 0.0038 | same across budgets 0/25/50/100 |
| 843 | asymmetric | student (ours) | 0.9529 | 0.0038 | same across budgets 0/25/50/100 |
| 841 | asymmetric | random | 0.0000 | 0.0037 | same across budgets 0/25/50/100 |
| 842 | asymmetric | random | 0.0000 | 0.0035 | same across budgets 0/25/50/100 |
| 843 | asymmetric | random | 0.0000 | 0.0035 | same across budgets 0/25/50/100 |
| 841 | asymmetric | uncertainty | 0.0270 | 0.0036 | same across budgets 0/25/50/100 |
| 842 | asymmetric | uncertainty | 0.0215 | 0.0035 | same across budgets 0/25/50/100 |
| 843 | asymmetric | uncertainty | 0.0212 | 0.0036 | same across budgets 0/25/50/100 |
| 841 | asymmetric | error_score | 0.0270 | 0.0038 | same across budgets 0/25/50/100 |
| 842 | asymmetric | error_score | 0.0215 | 0.0038 | same across budgets 0/25/50/100 |
| 843 | asymmetric | error_score | 0.0212 | 0.0038 | same across budgets 0/25/50/100 |
| 841 | asymmetric | student_quota_control | 0.9690 | 0.0037 | same across budgets 0/25/50/100 |
| 842 | asymmetric | student_quota_control | 0.9411 | 0.0035 | same across budgets 0/25/50/100 |
| 843 | asymmetric | student_quota_control | 0.9529 | 0.0036 | same across budgets 0/25/50/100 |
| 841 | boundary | student (ours) | 0.9692 | 0.0037 | same across budgets 0/25/50/100 |
| 842 | boundary | student (ours) | 0.9839 | 0.0038 | same across budgets 0/25/50/100 |
| 843 | boundary | student (ours) | 0.9707 | 0.0037 | same across budgets 0/25/50/100 |
| 841 | boundary | random | 0.0000 | 0.0036 | same across budgets 0/25/50/100 |
| 842 | boundary | random | 0.0000 | 0.0037 | same across budgets 0/25/50/100 |
| 843 | boundary | random | 0.0000 | 0.0037 | same across budgets 0/25/50/100 |
| 841 | boundary | uncertainty | 0.0218 | 0.0036 | same across budgets 0/25/50/100 |
| 842 | boundary | uncertainty | 0.0229 | 0.0037 | same across budgets 0/25/50/100 |
| 843 | boundary | uncertainty | 0.0218 | 0.0037 | same across budgets 0/25/50/100 |
| 841 | boundary | error_score | 0.0218 | 0.0037 | same across budgets 0/25/50/100 |
| 842 | boundary | error_score | 0.0229 | 0.0037 | same across budgets 0/25/50/100 |
| 843 | boundary | error_score | 0.0218 | 0.0038 | same across budgets 0/25/50/100 |
| 841 | boundary | student_quota_control | 0.9692 | 0.0036 | same across budgets 0/25/50/100 |
| 842 | boundary | student_quota_control | 0.9839 | 0.0037 | same across budgets 0/25/50/100 |
| 843 | boundary | student_quota_control | 0.9707 | 0.0037 | same across budgets 0/25/50/100 |
