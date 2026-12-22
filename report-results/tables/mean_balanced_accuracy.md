# Mean balanced accuracy (%)

Mean over seeds 841, 842, and 843. Values are **balanced accuracy**, not ordinary accuracy.
Methods: student (ours), random, uncertainty, error_score, student_quota_control (matched quota control; not error_score_quota_control).
`*` = sole best in row; `=` = tie for best at displayed precision.

| Scenario | Budget | student (ours) | random | uncertainty | error_score | student_quota_control |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| asymmetric | 0 | 85.48= | 85.48= | 85.48= | 85.48= | 85.48= |
| asymmetric | 25 | 86.37* | 85.52 | 85.62 | 86.14 | 85.61 |
| asymmetric | 50 | 86.71* | 85.54 | 85.57 | 86.22 | 85.83 |
| asymmetric | 100 | 86.88* | 85.70 | 85.58 | 86.33 | 85.87 |
| boundary | 0 | 83.97= | 83.97= | 83.97= | 83.97= | 83.97= |
| boundary | 25 | 84.15* | 83.91 | 83.98 | 83.92 | 84.03 |
| boundary | 50 | 84.42* | 83.98 | 84.16 | 84.14 | 84.22 |
| boundary | 100 | 85.17* | 84.17 | 84.42 | 84.11 | 84.30 |
