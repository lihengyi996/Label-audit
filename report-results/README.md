# Report results (Hengyi / Topic 1)

Generated from the frozen test metrics CSV. Does **not** rerun experiments or change ranking code.

## Input

```
/agent/repos/Label-audit/STAT841_Projects_Fall2026_v2/results/project1_hengyi_twostage_test/metrics.csv
```

Branch: `hengyi-ev-rank`.

## Regenerate everything

```bash
python3 /cursor/stores/bc-7b234a14-6825-4c5c-b68e-f9a802406a46/docs/report-results/scripts/generate_report_results.py
```

Optional flags:

```bash
python3 /cursor/stores/bc-7b234a14-6825-4c5c-b68e-f9a802406a46/docs/report-results/scripts/generate_report_results.py \
  --metrics /agent/repos/Label-audit/STAT841_Projects_Fall2026_v2/results/project1_hengyi_twostage_test/metrics.csv \
  --out /cursor/stores/bc-7b234a14-6825-4c5c-b68e-f9a802406a46/docs/report-results
```

Requires: Python 3, `numpy`, `matplotlib`.

## Outputs

| File | Description |
|---|---|
| `tables/mean_balanced_accuracy.md` / `.csv` | Mean BA across seeds × scenario × budget × method |
| `figures/six_panel_ba_recall_wrong.png` / `.pdf` | BA, recall_1, wrong-found vs budget (asymmetric & boundary) |
| `tables/runtime_comparison.md` / `.csv` | Selection vs fit time (static ranking deduped) |
| `tables/appendix_individual_results.md` / `.csv` | Per-seed cells for seeds 841–843 |
| `tables/paired_ba_differences.md` / `.csv` | student − error_score / student_quota_control |
| `findings-summary.md` | BA findings + draft claims to revise |

Focus methods: `student`, `random`, `uncertainty`, `error_score`, `student_quota_control`.
