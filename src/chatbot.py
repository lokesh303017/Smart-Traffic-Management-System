from __future__ import annotations

import re


def local_answer(question: str, context: dict) -> str:
    q = question.lower()
    if "density" in q or "congestion" in q:
        level = context.get("density", "unavailable")
        return f"The current supplied density result is {level}. This is not a live road measurement unless sourced from configured footage."
    if "count" in q:
        return f"The most recent supplied category counts are: {context.get('counts', {})}. No figure is fabricated."
    if "forecast" in q:
        return "A local linear baseline can be shown only when historical traffic volume values are supplied."
    if "camera" in q:
        return "Camera records include labels and optional coordinates. No GPS location is inferred."
    return "I can summarize supplied counts, density, camera records, forecasts, and anomaly results. Add a specific question or dataset."
