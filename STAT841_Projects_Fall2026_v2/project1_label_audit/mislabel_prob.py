"""Stage A — P̂(wrong): probability an observed train label is flipped.

Primary signal: runner out-of-fold logistic probabilities
p_oof[i] = P̂(y=1 | x_i) from 5 stratified folds (same units as error_score).

Optional calibration (clean validation only, no train oracle):
  1. Fit the course classifier on noisy train.
  2. Platt-calibrate P(y=1 | x) on clean val (logistic on logit-prob).
  3. Apply that map to p_oof, then convert class-conditionally to P̂(wrong):
       y_obs=1 → 1 − p_cal,   y_obs=0 → p_cal.
"""

import numpy as np
from scipy.special import logit
from sklearn.linear_model import LogisticRegression

from common import classifier


def probability_label_wrong(y_observed, p_oof):
    """Raw P̂(wrong) from OOF probs (uncalibrated)."""
    y = np.asarray(y_observed)
    p = np.asarray(p_oof, dtype=float)
    return np.where(y == 1, 1.0 - p, p)


def _platt_calibrate_probs(p_source, y_source, p_target):
    """Map probabilities through a 1-D Platt calibrator fit on (p_source, y_source)."""
    eps = 1e-6
    z_source = logit(np.clip(np.asarray(p_source, dtype=float), eps, 1.0 - eps))
    z_target = logit(np.clip(np.asarray(p_target, dtype=float), eps, 1.0 - eps))
    # Lightly regularized 1-D logistic on the logit score (Platt-style).
    calibrator = LogisticRegression(solver="lbfgs", max_iter=1000)
    calibrator.fit(z_source.reshape(-1, 1), np.asarray(y_source))
    return calibrator.predict_proba(z_target.reshape(-1, 1))[:, 1]


def calibrated_probability_label_wrong(
    y_observed, p_oof, X_train, X_validation, y_validation
):
    """Class-conditional P̂(wrong) after Platt-calibrating P(y=1|x) on clean val.

    Falls back to raw OOF P̂(wrong) if val is too small or degenerate for Platt.
    """
    y_val = np.asarray(y_validation)
    if len(y_val) < 4 or len(np.unique(y_val)) < 2:
        return probability_label_wrong(y_observed, p_oof)

    model = classifier().fit(X_train.T, y_observed)
    p_val = model.predict_proba(X_validation.T)[:, 1]
    try:
        p_cal = _platt_calibrate_probs(p_val, y_val, p_oof)
    except Exception:
        return probability_label_wrong(y_observed, p_oof)

    # Guard against non-finite calibrator output.
    if not np.isfinite(p_cal).all():
        return probability_label_wrong(y_observed, p_oof)

    y = np.asarray(y_observed)
    return np.where(y == 1, 1.0 - p_cal, p_cal)
