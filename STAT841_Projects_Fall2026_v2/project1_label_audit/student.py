"""Hengyi Li — expected-value static audit ranking for Project 1.

Score_i ≈ P̂(wrong_i) × max(0, ΔÛ_i)

  P̂(wrong_i)  Probability the observed train label is incorrect, from the
              runner's out-of-fold logistic probabilities (same units as the
              course error_score baseline; see mislabel_prob.py).

  ΔÛ_i        Approximate gain in soft validation balanced accuracy if we
              flip label i, via one Newton step on the fixed class-weighted
              logistic (see influence.py). Negative estimated gains are
              clipped to zero so we never prioritize flips that look harmful.

The runner calls rank(...) once, then audits the prefix of the returned
permutation under budgets 0 / 25 / 50 / 100. No train oracle is used here.
"""

import numpy as np

from common import classifier
from project1_label_audit.influence import (
    estimate_label_flip_updates,
    estimate_utility_gains,
)
from project1_label_audit.mislabel_prob import probability_label_wrong


def expected_value_scores(X_train, y_observed, X_validation, y_validation, p_oof):
    """Return the EV score for every training index (higher = audit sooner)."""
    # Term 1: clear mislabel probability from OOF probs.
    p_wrong = probability_label_wrong(y_observed, p_oof)

    # Term 2: approximate utility of correcting each point on clean val soft-BA.
    X = X_train.T
    model = classifier().fit(X, y_observed)
    parameter_updates = estimate_label_flip_updates(model, X, y_observed)
    delta_u = estimate_utility_gains(
        model, parameter_updates, X_validation.T, y_validation
    )

    # Expected value of an audit: only count helpful estimated corrections.
    return p_wrong * np.maximum(delta_u, 0.0)


def rank(X_train, y_observed, X_validation, y_validation, p_oof, seed):
    """Return a permutation of 0..n-1, most valuable audits first.

    ``seed`` is unused: the ranking is deterministic given p_oof and the data.
    Kept in the signature because the runner always passes it.
    """
    del seed  # static EV score; no RNG
    scores = expected_value_scores(
        X_train, y_observed, X_validation, y_validation, p_oof
    )
    return np.argsort(-scores, kind="stable")
