# Topic 1 flip→refit→test — test (seeds 841/842/843)

Eval split: runner `test` → metrics on **held-out clean test** (p1.py). Ranking still uses clean validation only.
Learner: StandardScaler + class-weighted LR (course fixed).
Budgets: 0/25/50/100. Methods: Hengyi two-stage (Stage B = **class-weighted val log-loss Δ**), error_score (+quota), Kai archive, Caleb archive.

## Balanced accuracy / minority recall / wrong-found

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

## Accuracy (%)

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

## Notes
- Largest H−Err BA cell: **boundary@100** (+1.06).
- Best vs Caleb BA: **boundary@100** (+0.85).
- Closest/worst vs Caleb BA: **boundary@25** (-0.23).
- Positive budgets where Hengyi BA > rival: error_score 6/6, Kai 3/6, Caleb 5/6.
- Artifacts: `results/project1_hengyi_twostage_test/`, `project1_kai_baseline_test/`, `project1_caleb_baseline_test/`.

