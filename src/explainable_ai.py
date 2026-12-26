from __future__ import annotations

import numpy as np


def linear_feature_importance(values: list[float], names: list[str] | None = None) -> dict:
    if not values:
        return {"features": [], "limitations": ["No measured values supplied"]}
    array = np.asarray(values, dtype=float)
    importance = np.abs(array - array.mean())
    total = float(importance.sum()) or 1.0
    labels = names or [f"feature_{i+1}" for i in range(len(values))]
    result = sorted(zip(labels, (importance / total).tolist()), key=lambda item: item[1], reverse=True)
    return {"features": result, "limitations": ["Descriptive only; not a causal model"]}
