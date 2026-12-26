from __future__ import annotations

import pandas as pd


def correlate_weather(frame: pd.DataFrame) -> pd.DataFrame:
    if frame.empty:
        return frame
    return frame.select_dtypes(include="number").corr()
