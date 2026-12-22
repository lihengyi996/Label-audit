# Paired balanced-accuracy differences

Per-seed differences in **balanced accuracy** (student − baseline), plus mean and sample SD over seeds 841–843. Reported in percentage points. No formal significance test; n = 3 seeds only — do not overstate.
Matched control is `student_quota_control` (not `error_score_quota_control`).

| Scenario | Budget | Contrast | Δ841 | Δ842 | Δ843 | Mean Δ | SD |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| asymmetric | 0 | student − error_score | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| asymmetric | 0 | student − student_quota_control | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| asymmetric | 25 | student − error_score | -0.558 | 0.652 | 0.583 | 0.226 | 0.679 |
| asymmetric | 25 | student − student_quota_control | 0.283 | 1.103 | 0.876 | 0.754 | 0.423 |
| asymmetric | 50 | student − error_score | -0.420 | 0.759 | 1.107 | 0.482 | 0.800 |
| asymmetric | 50 | student − student_quota_control | 0.139 | 0.961 | 1.517 | 0.872 | 0.693 |
| asymmetric | 100 | student − error_score | -0.384 | 0.642 | 1.397 | 0.552 | 0.894 |
| asymmetric | 100 | student − student_quota_control | 0.451 | 1.088 | 1.490 | 1.010 | 0.524 |
| boundary | 0 | student − error_score | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| boundary | 0 | student − student_quota_control | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| boundary | 25 | student − error_score | 0.102 | 0.445 | 0.147 | 0.231 | 0.186 |
| boundary | 25 | student − student_quota_control | -0.224 | 0.616 | -0.027 | 0.121 | 0.439 |
| boundary | 50 | student − error_score | -0.029 | 0.244 | 0.615 | 0.277 | 0.323 |
| boundary | 50 | student − student_quota_control | -0.268 | 0.545 | 0.324 | 0.200 | 0.420 |
| boundary | 100 | student − error_score | 0.450 | 1.595 | 1.144 | 1.063 | 0.577 |
| boundary | 100 | student − student_quota_control | 0.095 | 1.819 | 0.705 | 0.873 | 0.874 |
