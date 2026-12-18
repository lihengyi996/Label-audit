"""Hengyi Li — two-stage static audit ranking for Project 1.

Formula (final permutation, not a single product score):

  Stage A   a_i = P̂(wrong_i)
            OOF-based mislabel probability, Platt-calibrated on clean val
            so P(y=1|x) is calibrated, then class-conditional:
              y_obs=1 → 1−p_cal,  y_obs=0 → p_cal.
            (No train oracle.)

  Shortlist S = top SHORTLIST_K indices by a_i
            SHORTLIST_K = 200 (constant; documented here).

  Stage B   For i ∈ S only:  u_i = ΔÛ_i
            Primary: LOO-style class-weighted validation log-loss reduction
              ΔÛ_i = L_val(base) − L_val(flip i → refit course LR)
              (Caleb-style inverse-frequency weights on clean val).
            Fallback: Newton-step soft-BA gain if exact refits fail.
            Not used: hard val BA; Kai soft-BA × ensemble disagreement.

  Final rank:
            order = argsort_desc(u_i for i in S)  ||  argsort_desc(a_j for j ∉ S)
            i.e. shortlist first by Stage B, remaining points by Stage A
            (remaining treated as Stage-B utility 0 / unscored).

This replaces the earlier single product Score = P(wrong)×ΔU.
"""

import numpy as np

from project1_label_audit.influence import (
    estimate_label_flip_updates,
    estimate_utility_gains,
    exact_validation_utility_gains,
)
from project1_label_audit.mislabel_prob import calibrated_probability_label_wrong
from common import classifier

# Top candidates from Stage A that receive Stage-B ΔÛ re-ranking.
SHORTLIST_K = 200


def stage_a_scores(X_train, y_observed, X_validation, y_validation, p_oof):
    """P̂(wrong) for every training index (higher = more likely mislabeled)."""
    return calibrated_probability_label_wrong(
        y_observed, p_oof, X_train, X_validation, y_validation
    )


def stage_b_utility(X_train, y_observed, X_validation, y_validation, shortlist):
    """ΔÛ on the shortlist: exact weighted val log-loss Δ, else soft-BA fallback."""
    shortlist = np.asarray(shortlist, dtype=int)
    if len(shortlist) == 0:
        return np.array([], dtype=float)
    try:
        return exact_validation_utility_gains(
            X_train, y_observed, X_validation, y_validation, shortlist
        )
    except Exception:
        # Cheap Newton-step soft-BA if exact refits fail for any reason.
        X = X_train.T
        model = classifier().fit(X, y_observed)
        updates = estimate_label_flip_updates(model, X, y_observed)
        all_u = estimate_utility_gains(
            model, updates, X_validation.T, y_validation
        )
        return all_u[shortlist]


def two_stage_order(stage_a, stage_b_on_shortlist, shortlist, rest):
    """Concatenate Stage-B order of shortlist with Stage-A order of the rest."""
    shortlist = np.asarray(shortlist, dtype=int)
    rest = np.asarray(rest, dtype=int)
    short_order = shortlist[np.argsort(-np.asarray(stage_b_on_shortlist), kind="stable")]
    rest_order = rest[np.argsort(-np.asarray(stage_a)[rest], kind="stable")]
    return np.concatenate([short_order, rest_order])


def rank(X_train, y_observed, X_validation, y_validation, p_oof, seed):
    """Return a permutation of 0..n-1: Stage-B shortlist, then Stage-A tail.

    ``seed`` is unused (deterministic given data and p_oof); kept for the runner.
    """
    del seed
    n = len(y_observed)
    k = min(SHORTLIST_K, n)

    a = stage_a_scores(X_train, y_observed, X_validation, y_validation, p_oof)
    by_a = np.argsort(-a, kind="stable")
    shortlist = by_a[:k]
    rest = by_a[k:]

    u_short = stage_b_utility(
        X_train, y_observed, X_validation, y_validation, shortlist
    )
    return two_stage_order(a, u_short, shortlist, rest)
