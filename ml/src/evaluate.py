"""Shared evaluation helpers so every model is compared the same way."""
import numpy as np
from sklearn.metrics import confusion_matrix, f1_score, precision_score, recall_score


def evaluate(y_true, y_pred) -> dict:
    """Binary evaluation (1 = attack, 0 = benign)."""
    tn, fp, fn, tp = confusion_matrix(y_true, y_pred, labels=[0, 1]).ravel()
    return {
        "accuracy": float((tp + tn) / max(tp + tn + fp + fn, 1)),
        "precision": float(precision_score(y_true, y_pred, zero_division=0)),
        "recall": float(recall_score(y_true, y_pred, zero_division=0)),
        "f1": float(f1_score(y_true, y_pred, zero_division=0)),
        "false_positive_rate": float(fp / max(fp + tn, 1)),
        "confusion_matrix": np.array([[tn, fp], [fn, tp]]).tolist(),
    }
