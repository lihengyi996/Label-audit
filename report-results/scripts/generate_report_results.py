#!/usr/bin/env python3
"""Generate STAT 841 Topic 1 Results deliverables from saved metrics.csv.

Does not rerun experiments or touch the ranking algorithm.
Reads the frozen test metrics and writes tables + a six-panel figure.
"""
from __future__ import annotations

import argparse
import csv
import math
import statistics
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

REPO_METRICS = Path(
    "/agent/repos/Label-audit/STAT841_Projects_Fall2026_v2/"
    "results/project1_hengyi_twostage_test/metrics.csv"
)

FOCUS_METHODS = (
    "student",
    "random",
    "uncertainty",
    "error_score",
    "student_quota_control",
)
METHOD_LABELS = {
    "student": "student (ours)",
    "random": "random",
    "uncertainty": "uncertainty",
    "error_score": "error_score",
    "student_quota_control": "student_quota_control",
}
DISPLAY_ORDER = FOCUS_METHODS
SCENARIOS = ("asymmetric", "boundary")
BUDGETS = (0, 25, 50, 100)
SEEDS = (841, 842, 843)
PAIRED_BASELINES = ("error_score", "student_quota_control")


def load_rows(path: Path) -> list[dict]:
    with path.open(newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["seed"] = int(r["seed"])
        r["budget"] = int(r["budget"])
        for k in (
            "wrong_labels_found",
            "observed_class1_audits",
            "selection_seconds",
            "fit_seconds",
            "accuracy",
            "balanced_accuracy",
            "recall_0",
            "recall_1",
        ):
            r[k] = float(r[k])
    return rows


def mean(xs: list[float]) -> float:
    return sum(xs) / len(xs)


def sd(xs: list[float]) -> float:
    if len(xs) < 2:
        return float("nan")
    return statistics.stdev(xs)


def fmt_pct(x: float, digits: int = 2) -> str:
    return f"{100.0 * x:.{digits}f}"


def fmt_num(x: float, digits: int = 2) -> str:
    return f"{x:.{digits}f}"


def write_csv(path: Path, fieldnames: list[str], rows: list[dict]) -> None:
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for row in rows:
            w.writerow(row)


def md_table(headers: list[str], rows: list[list[str]], aligns: list[str] | None = None) -> str:
    if aligns is None:
        aligns = ["l"] + ["r"] * (len(headers) - 1)
    align_map = {"l": ":---", "r": "---:", "c": ":---:"}
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(align_map[a] for a in aligns) + " |",
    ]
    for row in rows:
        lines.append("| " + " | ".join(row) + " |")
    return "\n".join(lines)


def filter_rows(
    rows: list[dict],
    *,
    scenario: str | None = None,
    method: str | None = None,
    budget: int | None = None,
    seed: int | None = None,
) -> list[dict]:
    out = rows
    if scenario is not None:
        out = [r for r in out if r["scenario"] == scenario]
    if method is not None:
        out = [r for r in out if r["method"] == method]
    if budget is not None:
        out = [r for r in out if r["budget"] == budget]
    if seed is not None:
        out = [r for r in out if r["seed"] == seed]
    return out


def values(rows: list[dict], field: str) -> list[float]:
    return [r[field] for r in rows]


def mark_best(vals: dict[str, float], *, higher_better: bool = True, tol: float = 5e-5) -> dict[str, str]:
    """Return display marks: * sole best, = tie for best, '' otherwise."""
    if not vals:
        return {}
    best = max(vals.values()) if higher_better else min(vals.values())
    winners = [m for m, v in vals.items() if abs(v - best) <= tol]
    if len(winners) == 1:
        return {m: ("*" if m == winners[0] else "") for m in vals}
    return {m: ("=" if m in winners else "") for m in vals}


def build_mean_ba_table(rows: list[dict], out_dir: Path) -> None:
    csv_rows = []
    md_rows = []
    for scenario in SCENARIOS:
        for budget in BUDGETS:
            means = {}
            for method in DISPLAY_ORDER:
                xs = values(filter_rows(rows, scenario=scenario, method=method, budget=budget), "balanced_accuracy")
                assert len(xs) == 3, (scenario, method, budget, len(xs))
                means[method] = mean(xs)
            marks = mark_best(means)
            csv_row = {
                "scenario": scenario,
                "budget": budget,
                "n_seeds": 3,
            }
            md_cells = [scenario, str(budget)]
            for method in DISPLAY_ORDER:
                pct = 100.0 * means[method]
                csv_row[f"{method}_ba_pct"] = f"{pct:.6f}"
                md_cells.append(f"{pct:.2f}{marks[method]}")
            csv_rows.append(csv_row)
            md_rows.append(md_cells)

    headers_csv = ["scenario", "budget", "n_seeds"] + [f"{m}_ba_pct" for m in DISPLAY_ORDER]
    write_csv(out_dir / "mean_balanced_accuracy.csv", headers_csv, csv_rows)

    headers = ["Scenario", "Budget"] + [METHOD_LABELS[m] for m in DISPLAY_ORDER]
    body = (
        "# Mean balanced accuracy (%)\n\n"
        "Mean over seeds 841, 842, and 843. Values are **balanced accuracy**, not ordinary accuracy.\n"
        "Methods: student (ours), random, uncertainty, error_score, student_quota_control "
        "(matched quota control; not error_score_quota_control).\n"
        "`*` = sole best in row; `=` = tie for best at displayed precision.\n\n"
        + md_table(headers, md_rows)
        + "\n"
    )
    (out_dir / "mean_balanced_accuracy.md").write_text(body)


def build_appendix_table(rows: list[dict], out_dir: Path) -> None:
    csv_rows = []
    md_rows = []
    for seed in SEEDS:
        for scenario in SCENARIOS:
            for budget in BUDGETS:
                for method in DISPLAY_ORDER:
                    rs = filter_rows(rows, scenario=scenario, method=method, budget=budget, seed=seed)
                    assert len(rs) == 1
                    r = rs[0]
                    csv_rows.append(
                        {
                            "seed": seed,
                            "scenario": scenario,
                            "budget": budget,
                            "method": method,
                            "balanced_accuracy": f"{r['balanced_accuracy']:.16g}",
                            "accuracy": f"{r['accuracy']:.16g}",
                            "recall_1": f"{r['recall_1']:.16g}",
                            "wrong_labels_found": int(r["wrong_labels_found"]),
                            "selection_seconds": f"{r['selection_seconds']:.16g}",
                            "fit_seconds": f"{r['fit_seconds']:.16g}",
                        }
                    )
                    md_rows.append(
                        [
                            str(seed),
                            scenario,
                            str(budget),
                            METHOD_LABELS[method],
                            fmt_pct(r["balanced_accuracy"]),
                            fmt_pct(r["accuracy"]),
                            fmt_pct(r["recall_1"]),
                            str(int(r["wrong_labels_found"])),
                        ]
                    )

    write_csv(
        out_dir / "appendix_individual_results.csv",
        [
            "seed",
            "scenario",
            "budget",
            "method",
            "balanced_accuracy",
            "accuracy",
            "recall_1",
            "wrong_labels_found",
            "selection_seconds",
            "fit_seconds",
        ],
        csv_rows,
    )
    body = (
        "# Appendix: individual seed results\n\n"
        "All cells from `metrics.csv` for seeds 841–843 and focus methods. "
        "Balanced accuracy and accuracy shown as percent; wrong labels found as counts.\n\n"
        + md_table(
            [
                "Seed",
                "Scenario",
                "Budget",
                "Method",
                "BA (%)",
                "Accuracy (%)",
                "Recall_1 (%)",
                "Wrong found",
            ],
            md_rows,
        )
        + "\n"
    )
    (out_dir / "appendix_individual_results.md").write_text(body)


def unique_selection_seconds(rows: list[dict], scenario: str, method: str, seed: int) -> float:
    """Ranking is static: selection_seconds repeats across budgets; take the unique value."""
    xs = values(filter_rows(rows, scenario=scenario, method=method, seed=seed), "selection_seconds")
    uniq = sorted(set(round(x, 12) for x in xs))
    assert len(uniq) == 1, (scenario, method, seed, uniq)
    return float(uniq[0])


def build_runtime_table(rows: list[dict], out_dir: Path) -> None:
    """Account for static ranking: selection time is once per (seed, scenario, method)."""
    csv_rows = []
    md_summary = []
    md_detail = []

    # Per seed/scenario/method selection seconds (deduped)
    for scenario in SCENARIOS:
        for method in DISPLAY_ORDER:
            sel_by_seed = [
                unique_selection_seconds(rows, scenario, method, seed) for seed in SEEDS
            ]
            # Mean fit seconds across seeds and budgets (fitting happens per budget)
            fit_all = values(filter_rows(rows, scenario=scenario, method=method), "fit_seconds")
            fit_mean = mean(fit_all)
            # Total ranking cost for one seed/scenario (paid once)
            sel_mean = mean(sel_by_seed)
            csv_rows.append(
                {
                    "scenario": scenario,
                    "method": method,
                    "selection_seconds_mean_over_seeds": f"{sel_mean:.10f}",
                    "selection_seconds_seed_841": f"{sel_by_seed[0]:.10f}",
                    "selection_seconds_seed_842": f"{sel_by_seed[1]:.10f}",
                    "selection_seconds_seed_843": f"{sel_by_seed[2]:.10f}",
                    "fit_seconds_mean_over_seeds_and_budgets": f"{fit_mean:.10f}",
                    "note": "selection_seconds identical across budgets (static ranking)",
                }
            )
            md_summary.append(
                [
                    scenario,
                    METHOD_LABELS[method],
                    fmt_num(sel_mean, 4),
                    fmt_num(fit_mean, 4),
                ]
            )
            for seed, sel in zip(SEEDS, sel_by_seed):
                fits = values(
                    filter_rows(rows, scenario=scenario, method=method, seed=seed),
                    "fit_seconds",
                )
                md_detail.append(
                    [
                        str(seed),
                        scenario,
                        METHOD_LABELS[method],
                        fmt_num(sel, 4),
                        fmt_num(mean(fits), 4),
                        "same across budgets 0/25/50/100",
                    ]
                )

    write_csv(
        out_dir / "runtime_comparison.csv",
        [
            "scenario",
            "method",
            "selection_seconds_mean_over_seeds",
            "selection_seconds_seed_841",
            "selection_seconds_seed_842",
            "selection_seconds_seed_843",
            "fit_seconds_mean_over_seeds_and_budgets",
            "note",
        ],
        csv_rows,
    )

    body = (
        "# Runtime comparison\n\n"
        "Ranking is **static**: `selection_seconds` is computed once per "
        "(seed, scenario, method) and repeated across budgets in `metrics.csv`. "
        "The table below reports that unique selection time (mean over seeds), "
        "not a sum across budgets. `fit_seconds` is the classifier refit after "
        "auditing and does vary by budget; we report the mean over seeds and budgets.\n\n"
        "## Summary (mean over seeds)\n\n"
        + md_table(
            [
                "Scenario",
                "Method",
                "Selection (s, once)",
                "Fit (s, mean)",
            ],
            md_summary,
        )
        + "\n\n## Per-seed selection times\n\n"
        + md_table(
            [
                "Seed",
                "Scenario",
                "Method",
                "Selection (s)",
                "Fit mean (s)",
                "Note",
            ],
            md_detail,
        )
        + "\n"
    )
    (out_dir / "runtime_comparison.md").write_text(body)


def build_paired_diffs(rows: list[dict], out_dir: Path) -> None:
    csv_rows = []
    md_rows = []
    for scenario in SCENARIOS:
        for budget in BUDGETS:
            for baseline in PAIRED_BASELINES:
                per_seed = []
                for seed in SEEDS:
                    ours = filter_rows(
                        rows, scenario=scenario, method="student", budget=budget, seed=seed
                    )[0]["balanced_accuracy"]
                    base = filter_rows(
                        rows, scenario=scenario, method=baseline, budget=budget, seed=seed
                    )[0]["balanced_accuracy"]
                    diff = ours - base
                    per_seed.append(diff)
                    csv_rows.append(
                        {
                            "scenario": scenario,
                            "budget": budget,
                            "baseline": baseline,
                            "seed": seed,
                            "student_ba": f"{ours:.10f}",
                            "baseline_ba": f"{base:.10f}",
                            "diff_ba": f"{diff:.10f}",
                            "diff_ba_pct_points": f"{100.0 * diff:.10f}",
                            "mean_diff_ba_pct_points": "",
                            "sd_diff_ba_pct_points": "",
                            "row_type": "per_seed",
                        }
                    )
                m = mean(per_seed)
                s = sd(per_seed)
                csv_rows.append(
                    {
                        "scenario": scenario,
                        "budget": budget,
                        "baseline": baseline,
                        "seed": "mean",
                        "student_ba": "",
                        "baseline_ba": "",
                        "diff_ba": f"{m:.10f}",
                        "diff_ba_pct_points": f"{100.0 * m:.10f}",
                        "mean_diff_ba_pct_points": f"{100.0 * m:.10f}",
                        "sd_diff_ba_pct_points": f"{100.0 * s:.10f}",
                        "row_type": "summary",
                    }
                )
                md_rows.append(
                    [
                        scenario,
                        str(budget),
                        f"student − {baseline}",
                        fmt_num(100.0 * per_seed[0], 3),
                        fmt_num(100.0 * per_seed[1], 3),
                        fmt_num(100.0 * per_seed[2], 3),
                        fmt_num(100.0 * m, 3),
                        fmt_num(100.0 * s, 3),
                    ]
                )

    write_csv(
        out_dir / "paired_ba_differences.csv",
        [
            "scenario",
            "budget",
            "baseline",
            "seed",
            "student_ba",
            "baseline_ba",
            "diff_ba",
            "diff_ba_pct_points",
            "mean_diff_ba_pct_points",
            "sd_diff_ba_pct_points",
            "row_type",
        ],
        csv_rows,
    )
    body = (
        "# Paired balanced-accuracy differences\n\n"
        "Per-seed differences in **balanced accuracy** (student − baseline), "
        "plus mean and sample SD over seeds 841–843. "
        "Reported in percentage points. No formal significance test; "
        "n = 3 seeds only — do not overstate.\n"
        "Matched control is `student_quota_control` (not `error_score_quota_control`).\n\n"
        + md_table(
            [
                "Scenario",
                "Budget",
                "Contrast",
                "Δ841",
                "Δ842",
                "Δ843",
                "Mean Δ",
                "SD",
            ],
            md_rows,
        )
        + "\n"
    )
    (out_dir / "paired_ba_differences.md").write_text(body)


def make_six_panel_figure(rows: list[dict], fig_dir: Path) -> None:
    """2 scenarios × 3 metrics: BA, recall_1, wrong_labels_found vs budget."""
    metrics = (
        ("balanced_accuracy", "Balanced accuracy"),
        ("recall_1", "Minority recall (recall_1)"),
        ("wrong_labels_found", "Wrong labels found"),
    )
    colors = {
        "student": "#1f77b4",
        "random": "#7f7f7f",
        "uncertainty": "#2ca02c",
        "error_score": "#d62728",
        "student_quota_control": "#ff7f0e",
    }
    markers = {
        "student": "o",
        "random": "s",
        "uncertainty": "^",
        "error_score": "D",
        "student_quota_control": "v",
    }

    plt.rcParams.update(
        {
            "font.size": 9,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "figure.dpi": 150,
        }
    )
    fig, axes = plt.subplots(2, 3, figsize=(12.5, 7.2), sharex="col")
    for i, scenario in enumerate(SCENARIOS):
        for j, (field, ylabel) in enumerate(metrics):
            ax = axes[i, j]
            for method in DISPLAY_ORDER:
                ys = []
                for budget in BUDGETS:
                    xs = values(
                        filter_rows(rows, scenario=scenario, method=method, budget=budget),
                        field,
                    )
                    assert len(xs) == 3
                    ys.append(mean(xs) if field == "wrong_labels_found" else 100.0 * mean(xs))
                ax.plot(
                    BUDGETS,
                    ys,
                    marker=markers[method],
                    color=colors[method],
                    label=METHOD_LABELS[method],
                    linewidth=1.6,
                    markersize=5,
                )
            ax.set_title(f"{scenario} — {ylabel}", fontsize=10)
            ax.set_xlabel("Audit budget")
            if field == "wrong_labels_found":
                ax.set_ylabel("Count")
            else:
                ax.set_ylabel("Percent")
            ax.set_xticks(BUDGETS)
            ax.grid(alpha=0.25)

    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(
        handles,
        labels,
        loc="lower center",
        ncol=5,
        fontsize=8,
        frameon=False,
        bbox_to_anchor=(0.5, 0.01),
    )
    fig.suptitle(
        "Mean over seeds 841–843 · student_quota_control is the matched control",
        fontsize=11,
        y=0.98,
    )
    fig.tight_layout(rect=(0, 0.06, 1, 0.95))
    png = fig_dir / "six_panel_ba_recall_wrong.png"
    pdf = fig_dir / "six_panel_ba_recall_wrong.pdf"
    fig.savefig(png, dpi=300)
    fig.savefig(pdf)
    plt.close(fig)


def verify_against_csv(rows: list[dict], tables_dir: Path) -> None:
    """Spot-check that generated mean BA matches a direct re-read of metrics.csv."""
    mean_path = tables_dir / "mean_balanced_accuracy.csv"
    with mean_path.open() as f:
        gen = list(csv.DictReader(f))
    for g in gen:
        scenario = g["scenario"]
        budget = int(g["budget"])
        for method in DISPLAY_ORDER:
            xs = values(
                filter_rows(rows, scenario=scenario, method=method, budget=budget),
                "balanced_accuracy",
            )
            expected = 100.0 * mean(xs)
            got = float(g[f"{method}_ba_pct"])
            if abs(expected - got) > 5e-6:  # CSV stores 6 decimal places
                raise AssertionError(f"Mismatch {scenario} {budget} {method}: {expected} vs {got}")

    # Ensure we never pulled error_score_quota_control into focus tables
    appendix = (tables_dir / "appendix_individual_results.csv").read_text()
    assert "error_score_quota_control" not in appendix
    assert "student_quota_control" in appendix

    # Accuracy must not equal BA for positive-budget student cells (sanity)
    for scenario in SCENARIOS:
        for budget in (25, 50, 100):
            for seed in SEEDS:
                r = filter_rows(
                    rows, scenario=scenario, method="student", budget=budget, seed=seed
                )[0]
                if abs(r["accuracy"] - r["balanced_accuracy"]) < 1e-12:
                    raise AssertionError("accuracy equals BA unexpectedly; check columns")


def build_findings(rows: list[dict], out_dir: Path) -> None:
    # Gather key BA facts
    facts = []
    for scenario in SCENARIOS:
        for budget in BUDGETS:
            means = {
                m: mean(
                    values(
                        filter_rows(rows, scenario=scenario, method=m, budget=budget),
                        "balanced_accuracy",
                    )
                )
                for m in DISPLAY_ORDER
            }
            acc_means = {
                m: mean(
                    values(
                        filter_rows(rows, scenario=scenario, method=m, budget=budget),
                        "accuracy",
                    )
                )
                for m in DISPLAY_ORDER
            }
            facts.append((scenario, budget, means, acc_means))

    # Paired mean diffs vs error_score and quota
    paired_notes = []
    for scenario in SCENARIOS:
        for budget in (25, 50, 100):
            for baseline in PAIRED_BASELINES:
                diffs = []
                for seed in SEEDS:
                    ours = filter_rows(
                        rows, scenario=scenario, method="student", budget=budget, seed=seed
                    )[0]["balanced_accuracy"]
                    base = filter_rows(
                        rows, scenario=scenario, method=baseline, budget=budget, seed=seed
                    )[0]["balanced_accuracy"]
                    diffs.append(100.0 * (ours - base))
                paired_notes.append(
                    (scenario, budget, baseline, mean(diffs), sd(diffs), min(diffs), max(diffs))
                )

    # Count how often student is sole BA best among focus methods at positive budgets
    sole_best = 0
    ties = 0
    not_best = 0
    for scenario in SCENARIOS:
        for budget in (25, 50, 100):
            means = {
                m: mean(
                    values(
                        filter_rows(rows, scenario=scenario, method=m, budget=budget),
                        "balanced_accuracy",
                    )
                )
                for m in DISPLAY_ORDER
            }
            marks = mark_best(means)
            if marks["student"] == "*":
                sole_best += 1
            elif marks["student"] == "=":
                ties += 1
            else:
                not_best += 1

    # Largest accuracy vs BA gap for student at positive budgets
    gap_examples = []
    for scenario, budget, means, acc_means in facts:
        if budget == 0:
            continue
        gap_examples.append(
            (
                scenario,
                budget,
                100.0 * acc_means["student"],
                100.0 * means["student"],
                100.0 * (acc_means["student"] - means["student"]),
                100.0 * (acc_means["student"] - acc_means["error_score"]),
                100.0 * (means["student"] - means["error_score"]),
            )
        )

    lines = []
    lines.append("# Findings summary (balanced accuracy)\n")
    lines.append(
        "Source: `STAT841_Projects_Fall2026_v2/results/project1_hengyi_twostage_test/metrics.csv` "
        "on branch `hengyi-ev-rank`. All numbers below are **balanced accuracy (BA)** unless noted. "
        "n = 3 seeds; differences are descriptive only.\n"
    )
    lines.append("## What the BA numbers say\n")
    lines.append(
        f"- Among the five focus methods, student is sole-best on mean BA in "
        f"**{sole_best}/6** positive-budget cells (asymmetric/boundary × 25/50/100); "
        f"ties={ties}, not-best={not_best}."
    )
    lines.append(
        "- Absolute BA gains over `error_score` are modest: roughly **+0.2 to +0.6** points "
        "on asymmetric noise and **+0.2 to +1.1** on boundary (largest at boundary@100)."
    )
    lines.append(
        "- Gains over `student_quota_control` are also positive at every positive budget, "
        "but typically under **~1** BA point; the quota match already captures some of the "
        "observed-class audit composition."
    )
    lines.append(
        "- Minority recall (`recall_1`) for student **falls** as budget grows (asymmetric "
        "~90.0% → ~87.1%; boundary ~92.8% → ~90.8%), while random/uncertainty stay flatter. "
        "Wrong-labels-found still strongly favors student on boundary."
    )
    lines.append(
        "- Ordinary **accuracy** gaps vs `error_score` are larger than BA gaps "
        "(e.g. boundary@100: about **+3.0** accuracy points vs about **+1.1** BA points). "
        "Drafts that lead with accuracy overstate the balanced-accuracy story."
    )
    lines.append(
        "- Per-seed BA is **mixed** vs `error_score` on asymmetric noise (seed 841 negative at "
        "all positive budgets); do not claim a universal per-seed BA win.\n"
    )

    lines.append("## Claims in existing drafts that need to change\n")
    lines.append(
        "Checked against: `docs/section-4-results.md`, `docs/section-4-results-short.md`, "
        "`docs/section-5-discussion.md`, `docs/hengyi-two-stage-method-results.md`, "
        "`docs/abstract-draft.md`.\n"
    )
    lines.append(
        "1. **Primary metric framing (`section-4-results.md`, `section-4-results-short.md`, "
        "`section-5-discussion.md`, `abstract-draft.md`).** "
        "These drafts lead with ordinary **accuracy** as the main success claim "
        "(\"highest accuracy at every positive budget\", \"answer is yes for accuracy\"). "
        "For the course/report primary metric, rewrite around **balanced accuracy**. "
        "Accuracy can stay as a secondary table, but BA should be Table 1 and the abstract "
        "metric list should put BA first (the abstract currently lists accuracy before "
        "minority recall and omits BA)."
    )
    lines.append(
        "2. **Magnitude language (`section-4-results*.md`, `section-5-discussion.md`).** "
        "Phrases like “the gap is larger” / “accuracy rises more clearly” on boundary are "
        "true for accuracy and wrong-found, but BA gains remain small in absolute terms "
        "(max mean student−error_score ≈ **+1.06** BA points at boundary@100). "
        "Tone down “large gap” wording when speaking about classifier quality under BA."
    )
    lines.append(
        "3. **Per-seed “higher on every seed” claim (`section-4-results.md` Table 4 narrative).** "
        "The draft says our ranking has higher **test accuracy** than error_score and quota "
        "on every seed. That statement must **not** be copied to BA: on asymmetric noise, seed "
        "**841** has **negative** student−error_score BA diffs at budgets 25/50/100 "
        "(about −0.56, −0.42, −0.38 points). Mean BA still favors student because seeds 842–843 "
        "are positive, but the per-seed pattern is mixed. Prefer the paired BA table "
        "(`paired_ba_differences.md`) and do not claim statistical significance (n = 3)."
    )
    lines.append(
        "4. **Quota-control identity.** Drafts correctly use the matched control as "
        "`student_quota_control` in the coding note; keep that label in all BA tables. "
        "Do **not** substitute `error_score_quota_control`."
    )
    lines.append(
        "5. **`hengyi-two-stage-method-results.md` is mostly aligned on BA** "
        "(it already reports BA tables and H−Err BA cells). Keep those BA numbers; "
        "they match this CSV. Still soften any residual language that treats accuracy "
        "gaps as the same size as BA gaps when summarizing for the graded report."
    )
    lines.append(
        "6. **Abstract metric list (`abstract-draft.md`).** "
        "Add balanced accuracy explicitly; do not imply the evaluation is accuracy-led.\n"
    )

    lines.append("## Compact BA reference (mean %, seeds 841–843)\n")
    lines.append(
        md_table(
            ["Scenario", "Budget", "student", "random", "uncertainty", "error_score", "quota"],
            [
                [
                    sc,
                    str(b),
                    f"{100*means['student']:.2f}",
                    f"{100*means['random']:.2f}",
                    f"{100*means['uncertainty']:.2f}",
                    f"{100*means['error_score']:.2f}",
                    f"{100*means['student_quota_control']:.2f}",
                ]
                for sc, b, means, _ in facts
            ],
        )
    )
    lines.append("")
    lines.append("## Mean paired BA differences (percentage points)\n")
    lines.append(
        md_table(
            ["Scenario", "Budget", "Contrast", "Mean Δ", "SD"],
            [
                [
                    sc,
                    str(b),
                    f"student − {base}",
                    f"{m:.3f}",
                    f"{s:.3f}",
                ]
                for sc, b, base, m, s, _, _ in paired_notes
            ],
        )
    )
    lines.append("")
    (out_dir / "findings-summary.md").write_text("\n".join(lines) + "\n")


def write_readme(out_dir: Path, metrics_path: Path) -> None:
    text = f"""# Report results (Hengyi / Topic 1)

Generated from the frozen test metrics CSV. Does **not** rerun experiments or change ranking code.

## Input

```
{metrics_path}
```

Branch: `hengyi-ev-rank`.

## Regenerate everything

```bash
python3 {out_dir / 'scripts' / 'generate_report_results.py'}
```

Optional flags:

```bash
python3 {out_dir / 'scripts' / 'generate_report_results.py'} \\
  --metrics {metrics_path} \\
  --out {out_dir}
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
"""
    (out_dir / "README.md").write_text(text)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--metrics", type=Path, default=REPO_METRICS)
    p.add_argument(
        "--out",
        type=Path,
        default=Path("/cursor/stores/bc-7b234a14-6825-4c5c-b68e-f9a802406a46/docs/report-results"),
    )
    args = p.parse_args()
    out = args.out
    tables = out / "tables"
    figures = out / "figures"
    scripts = out / "scripts"
    for d in (tables, figures, scripts):
        d.mkdir(parents=True, exist_ok=True)

    rows = load_rows(args.metrics)
    assert len(rows) == 144
    methods = sorted(set(r["method"] for r in rows))
    assert "student_quota_control" in methods
    assert "error_score_quota_control" in methods  # present in CSV but not used as matched control

    build_mean_ba_table(rows, tables)
    build_appendix_table(rows, tables)
    build_runtime_table(rows, tables)
    build_paired_diffs(rows, tables)
    make_six_panel_figure(rows, figures)
    build_findings(rows, out)
    write_readme(out, args.metrics)
    verify_against_csv(rows, tables)
    print(f"Wrote deliverables under {out}")


if __name__ == "__main__":
    main()
