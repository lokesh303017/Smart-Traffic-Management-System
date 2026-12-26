from __future__ import annotations

import pandas as pd


def category_distribution(records: list[dict]) -> pd.DataFrame:
    rows = []
    for record in records:
        counts = record.get("payload", {}).get("counts", {})
        if isinstance(counts, dict):
            rows.extend({"category": key, "count": value} for key, value in counts.items())
    return pd.DataFrame(rows).groupby("category", as_index=False)["count"].sum() if rows else pd.DataFrame(columns=["category", "count"])
