"""Estimate P̂(wrong) — the probability that an observed train label is flipped.

Uses the runner-provided out-of-fold probability p_oof[i] = P̂(y=1 | x_i)
from the fixed class-weighted logistic learner (5 stratified folds).
This is the same signal as the course `error_score` baseline, kept as an
explicit probability so the expected-value ranking stays interpretable.
"""

import numpy as np


def probability_label_wrong(y_observed, p_oof):
    """Return P̂(observed label ≠ clean label) for each training index.

    If the observed label is 1, a mistake means the true class is 0, so
    P̂(wrong) = 1 - p_oof. If the observed label is 0, P̂(wrong) = p_oof.
    """
    y = np.asarray(y_observed)
    p = np.asarray(p_oof, dtype=float)
    return np.where(y == 1, 1.0 - p, p)
