"""Stage B utility helpers — ΔÛ for shortlist re-ranking.

Primary utility (exact LOO on the Stage-A shortlist):
  class-weighted validation log-loss reduction
  ΔÛ_i = L_val(base) − L_val(flip i)
  where L_val is sklearn log_loss with inverse-frequency class weights on
  the clean validation set (Caleb-style). Positive ΔÛ means flipping i
  is estimated to help the weighted val likelihood.

Fallback (cheap Newton-step influence):
  soft validation balanced-accuracy gain (same as archived Kai influence).

Not used: Kai soft-BA × ensemble-disagreement product; hard val BA as Stage B.
"""

import numpy as np
from scipy.special import expit
from sklearn.metrics import log_loss

from common import classifier


def estimate_label_flip_updates(model, X_train, y_observed):
    """Return one estimated parameter shift θ̂_flip_i − θ̂ per candidate i.

    Uses a single Newton step on the class-weighted logistic objective:
    Δθ ≈ −H^{-1} Δg, where Δg is the gradient change from flipping label i
    (including the global inverse-frequency class-weight rebalance).
    """
    scaler, logistic = model.named_steps.values()
    design = np.column_stack((scaler.transform(X_train), np.ones(len(y_observed))))
    probabilities = model.predict_proba(X_train)[:, 1]
    class_counts = np.bincount(y_observed, minlength=2)
    class_weights = len(y_observed) / (2 * class_counts)

    # Hessian of the summed training objective. Intercept has no L2 penalty.
    curvature = class_weights[y_observed] * probabilities * (1 - probabilities)
    hessian = design.T @ (curvature[:, None] * design)
    hessian[:-1, :-1] += np.eye(design.shape[1] - 1) / logistic.C

    residuals = probabilities - y_observed
    gradients = residuals[:, None] * design
    class_gradients = np.stack(
        (gradients[y_observed == 0].sum(axis=0), gradients[y_observed == 1].sum(axis=0))
    )

    # A flip changes both inverse-frequency weights used by the evaluator.
    flipped_labels = 1 - y_observed
    rows = np.arange(len(y_observed))
    corrected_counts = np.tile(class_counts, (len(rows), 1))
    corrected_counts[rows, y_observed] -= 1
    corrected_counts[rows, flipped_labels] += 1
    corrected_weights = len(rows) / (2 * corrected_counts)
    gradient_changes = (corrected_weights - class_weights) @ class_gradients

    # Replace the candidate's own contribution after reweighting its old class.
    candidate_change = (
        corrected_weights[rows, flipped_labels] * (probabilities - flipped_labels)
        - corrected_weights[rows, y_observed] * residuals
    )
    gradient_changes += candidate_change[:, None] * design
    return -np.linalg.solve(hessian, gradient_changes.T).T


def estimate_utility_gains(model, parameter_updates, X_validation, y_validation):
    """Fallback ΔÛ_i: change in soft validation balanced accuracy if label i flips.

    Soft BA = average over validation classes of mean sigmoid(±margin).
    Positive values mean the approximate refit would improve val soft-BA.
    Used only when exact LOO log-loss gains fail.
    """
    scaler = model.named_steps["standardscaler"]
    design = np.column_stack((scaler.transform(X_validation), np.ones(len(y_validation))))
    label_signs = 2 * y_validation.astype(float) - 1
    margins = label_signs * model.decision_function(X_validation)
    updated_margins = margins[:, None] + label_signs[:, None] * (design @ parameter_updates.T)

    # Equal total weight per validation class; smooth the decision threshold.
    validation_weights = 0.5 / np.bincount(y_validation, minlength=2)[y_validation]
    return validation_weights @ (expit(updated_margins) - expit(margins[:, None]))


def _class_balanced_val_weights(y_validation):
    """Inverse-frequency weights so each class has equal total mass (Caleb-style)."""
    y = np.asarray(y_validation)
    n = len(y)
    counts = np.bincount(y, minlength=2).astype(float)
    return np.where(y == 1, n / (2.0 * counts[1]), n / (2.0 * counts[0]))


def exact_validation_utility_gains(
    X_train, y_observed, X_validation, y_validation, indices
):
    """LOO-style ΔÛ: for each index, flip → refit course LR → Δ weighted val log-loss.

    ΔÛ_i = L_val(base) − L_val(after flipping i). Positive = estimated improvement.
    X_* are d-by-n as stored by the runner. ``indices`` is the Stage-A shortlist.
    Returns an array of length len(indices). No train oracle.
    """
    X = np.asarray(X_train).T
    X_val = np.asarray(X_validation).T
    y = np.asarray(y_observed).copy()
    y_val = np.asarray(y_validation)
    w_val = _class_balanced_val_weights(y_val)

    base_model = classifier().fit(X, y)
    base_prob = base_model.predict_proba(X_val)[:, 1]
    base_loss = log_loss(y_val, base_prob, sample_weight=w_val, labels=[0, 1])

    gains = np.empty(len(indices), dtype=float)
    for j, i in enumerate(indices):
        old = int(y[i])
        y[i] = 1 - old
        prob = classifier().fit(X, y).predict_proba(X_val)[:, 1]
        loss = log_loss(y_val, prob, sample_weight=w_val, labels=[0, 1])
        gains[j] = base_loss - loss
        y[i] = old
    return gains


# Back-compat alias used by archived Kai baseline snapshots.
estimate_balanced_accuracy_gains = estimate_utility_gains
