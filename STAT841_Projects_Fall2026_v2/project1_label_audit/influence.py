"""Estimate ΔÛ — the utility gain of correcting one training label.

Utility here is soft balanced accuracy on the allowed clean validation set
(each class gets equal total weight; hard 0/1 decisions are smoothed with a
sigmoid so the score is differentiable in the logistic parameters).

For each candidate i we:
  1. Approximate the class-weighted logistic parameter shift if y_i flips.
  2. Propagate that shift to validation margins.
  3. Return the change in soft balanced accuracy (positive ⇒ helpful flip).

This is the same spirit as Kai's influence helper, kept as a readable ΔÛ
term for the expected-value score Score_i = P̂(wrong_i) × max(0, ΔÛ_i).
"""

import numpy as np
from scipy.special import expit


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
    """ΔÛ_i: change in soft validation balanced accuracy if label i is flipped.

    Soft BA = average over validation classes of mean sigmoid(±margin).
    Positive values mean the approximate refit would improve val soft-BA.
    """
    scaler = model.named_steps["standardscaler"]
    design = np.column_stack((scaler.transform(X_validation), np.ones(len(y_validation))))
    label_signs = 2 * y_validation.astype(float) - 1
    margins = label_signs * model.decision_function(X_validation)
    updated_margins = margins[:, None] + label_signs[:, None] * (design @ parameter_updates.T)

    # Equal total weight per validation class; smooth the decision threshold.
    validation_weights = 0.5 / np.bincount(y_validation, minlength=2)[y_validation]
    return validation_weights @ (expit(updated_margins) - expit(margins[:, None]))


# Back-compat alias used by archived Kai baseline snapshots.
estimate_balanced_accuracy_gains = estimate_utility_gains
