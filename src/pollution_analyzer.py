from __future__ import annotations

import pandas as pd


def summarize_pollution(rows: list[dict]) -> pd.DataFrame:
    frame = pd.DataFrame(rows)
    if frame.empty:
        return frame
    numeric = frame.select_dtypes(include="number")
    return numeric.describe().T
