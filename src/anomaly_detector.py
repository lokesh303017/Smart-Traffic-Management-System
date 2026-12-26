from __future__ import annotations

import numpy as np


def isolation_forest_scores(values: list[float]) -> list[float]:
    if len(values) < 3:
        return [0.0] * len(values)
    try:
        from sklearn.ensemble import IsolationForest
        model = IsolationForest(contamination="auto", random_state=42)
        array = np.asarray(values).reshape(-1, 1)
        model.fit(array)
        return (-model.score_samples(array)).round(4).tolist()
    except ImportError:
        mean = float(np.mean(values))
        std = float(np.std(values) or 1.0)
        return [round(abs((v - mean) / std), 4) for v in values]
