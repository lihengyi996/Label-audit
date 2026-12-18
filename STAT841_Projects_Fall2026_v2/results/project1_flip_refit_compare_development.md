# Topic 1 flip→refit→test — development (seeds 841/842/843)

Eval split: runner `development` → metrics on **clean validation** (p1.py).
Learner: StandardScaler + class-weighted LR (course fixed).
Budgets: 0/25/50/100. Methods: Hengyi two-stage (Stage B = **class-weighted val log-loss Δ**), error_score (+quota), Kai archive, Caleb archive.

| Scenario | Bud | Hengyi BA% | MinR% | Wrong | Err BA% | Wrong | Kai BA% | Wrong | Caleb BA% | Wrong | H−Err |
|----------|----:|-----------:|------:|------:|--------:|------:|---------:|------:|----------:|------:|------:|
| asymmetric | 0 | 83.79 | 86.37 | 0.0 | 83.79 | 0.0 | 83.79 | 0.0 | 83.79 | 0.0 | +0.00 |
| asymmetric | 25 | 84.10 | 83.46 | 23.3 | 83.52 | 23.3 | 83.55 | 23.0 | 84.11 | 23.3 | +0.58 |
| asymmetric | 50 | 84.54 | 82.34 | 42.0 | 83.36 | 43.0 | 84.74 | 45.3 | 84.69 | 42.0 | +1.18 |
| asymmetric | 100 | 84.58 | 81.23 | 78.0 | 83.95 | 73.7 | 84.46 | 81.3 | 85.49 | 72.7 | +0.62 |
| boundary | 0 | 82.86 | 88.30 | 0.0 | 82.86 | 0.0 | 82.86 | 0.0 | 82.86 | 0.0 | +0.00 |
| boundary | 25 | 84.30 | 90.39 | 22.7 | 82.40 | 10.3 | 83.16 | 18.7 | 83.75 | 18.0 | +1.90 |
| boundary | 50 | 84.45 | 89.49 | 43.0 | 82.30 | 18.7 | 83.40 | 32.0 | 83.75 | 25.3 | +2.15 |
| boundary | 100 | 84.18 | 86.58 | 82.0 | 82.59 | 32.3 | 83.50 | 58.0 | 83.39 | 40.3 | +1.59 |

## Notes
- Stage B objective this turn: **class-weighted validation log-loss reduction** (Caleb-style). Soft-BA remains influence fallback only. Stage A + two-stage shell unchanged.
- Smoke (seed 841) OK; full 3-seed mean vs prior hard-BA Stage B below.
- Largest H−Err cell: **boundary@50** (+2.15 BA).
- Closest/worst vs Caleb: **asymmetric@100** (H−Caleb -0.91).
- Kai/Caleb columns reused from prior baseline runs on this branch (archives unchanged).

## Before → after (Hengyi BA%, Stage B hard BA → weighted log-loss Δ)

| Scenario | Bud | Before BA% | After BA% | Δ | Before MinR% | After MinR% |
|----------|----:|-----------:|----------:|--:|-------------:|------------:|
| asymmetric | 0 | 83.79 | 83.79 | -0.00 | 86.37 | 86.37 |
| asymmetric | 25 | 83.46 | 84.10 | +0.64 | 82.55 | 83.46 |
| asymmetric | 50 | 84.64 | 84.54 | -0.10 | 82.55 | 82.34 |
| asymmetric | 100 | 83.21 | 84.58 | +1.37 | 77.34 | 81.23 |
| boundary | 0 | 82.86 | 82.86 | -0.00 | 88.30 | 88.30 |
| boundary | 25 | 82.80 | 84.30 | +1.50 | 87.19 | 90.39 |
| boundary | 50 | 83.09 | 84.45 | +1.36 | 87.19 | 89.49 |
| boundary | 100 | 82.52 | 84.18 | +1.66 | 84.28 | 86.58 |

**Recommendation:** Keep two-stage with Stage-B weighted log-loss Δ as the active ranking; development BA now leads error_score at every positive budget and is competitive with/ahead of Kai–Caleb on most cells. Next lever only if test-split confirms otherwise.
