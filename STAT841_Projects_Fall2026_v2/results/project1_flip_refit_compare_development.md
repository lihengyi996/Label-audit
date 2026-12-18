# Topic 1 flip→refit→test — development (seeds 841/842/843)

Eval split: runner `development` → metrics on **clean validation** (p1.py).
Learner: StandardScaler + class-weighted LR (course fixed).
Budgets: 0/25/50/100. Methods: Hengyi two-stage (Stage B = **class-weighted val log-loss Δ**), error_score (+quota), Kai archive, Caleb archive.

## Balanced accuracy / minority recall / wrong-found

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

## Accuracy (%)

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

## Notes
- Largest H−Err BA cell: **boundary@50** (+2.15).
- Best vs Caleb BA: **boundary@100** (+0.79).
- Closest/worst vs Caleb BA: **asymmetric@100** (-0.91).
- Positive budgets where Hengyi BA > rival: error_score 6/6, Kai 5/6, Caleb 3/6.
- Artifacts: `results/project1_hengyi_twostage_development/`, `project1_kai_baseline_development/`, `project1_caleb_baseline_development/`.

