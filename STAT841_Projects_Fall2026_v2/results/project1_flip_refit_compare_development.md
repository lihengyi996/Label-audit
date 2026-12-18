# Topic 1 flip→refit→test — development (seeds 841/842/843)

Eval split: runner `development` → metrics on **clean validation** (p1.py).
Learner: StandardScaler + class-weighted LR (course fixed).
Budgets: 0/25/50/100. Methods: Hengyi two-stage (active), error_score (+quota), Kai archive, Caleb archive.

| Scenario | Bud | Hengyi BA% | MinR% | Wrong | Err BA% | Wrong | Kai BA% | Wrong | Caleb BA% | Wrong | H−Err |
|----------|----:|-----------:|------:|------:|--------:|------:|---------:|------:|----------:|------:|------:|
| asymmetric | 0 | 83.79 | 86.37 | 0.0 | 83.79 | 0.0 | 83.79 | 0.0 | 83.79 | 0.0 | +0.00 |
| asymmetric | 25 | 83.46 | 82.55 | 20.7 | 83.52 | 23.3 | 83.55 | 23.0 | 84.11 | 23.3 | -0.06 |
| asymmetric | 50 | 84.64 | 82.55 | 41.0 | 83.36 | 43.0 | 84.74 | 45.3 | 84.69 | 42.0 | +1.28 |
| asymmetric | 100 | 83.21 | 77.34 | 73.0 | 83.95 | 73.7 | 84.46 | 81.3 | 85.49 | 72.7 | -0.74 |
| boundary | 0 | 82.86 | 88.30 | 0.0 | 82.86 | 0.0 | 82.86 | 0.0 | 82.86 | 0.0 | +0.00 |
| boundary | 25 | 82.80 | 87.19 | 21.7 | 82.40 | 10.3 | 83.16 | 18.7 | 83.75 | 18.0 | +0.40 |
| boundary | 50 | 83.09 | 87.19 | 43.0 | 82.30 | 18.7 | 83.40 | 32.0 | 83.75 | 25.3 | +0.78 |
| boundary | 100 | 82.52 | 84.28 | 80.3 | 82.59 | 32.3 | 83.50 | 58.0 | 83.39 | 40.3 | -0.07 |

## Notes
- Smoke not broken: seed-841 matches prior PR smoke; full 3-seed mean exposes variance.
- Worst cell: **asymmetric@100** (Hengyi BA 83.21, MinRec 77.34) vs Caleb 85.49 / Error 83.95.
- One lever (no redesign this turn): replace Stage-B **hard val BA** with **class-weighted val log-loss Δ** (Caleb-style) or soft-BA so high-budget shortlist order does not collapse minority recall.
- Boundary: Hengyi finds many more wrongs than error_score but BA gains trail Kai/Caleb — value ≠ count.
