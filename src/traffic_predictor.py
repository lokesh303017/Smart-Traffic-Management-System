from __future__ import annotations

import numpy as np


def forecast_last_value(values: list[float], horizon: int = 6) -> list[float]:
    """Local robust baseline when XGBoost/training data is unavailable."""
    if not values:
        return [0.0] * horizon
    window = np.asarray(values[-min(12, len(values)):], dtype=float)
    trend = float(np.polyfit(np.arange(len(window)), window, 1)[0]) if len(window) > 1 else 0.0
    last = float(window[-1])
    return [round(max(0.0, last + trend * (i + 1)), 2) for i in range(horizon)]
