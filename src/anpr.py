from __future__ import annotations

import re


def mask_plate(text: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-Z0-9]", "", text).upper()
    if len(cleaned) <= 4:
        return "*" * len(cleaned)
    return cleaned[:2] + "*" * max(2, len(cleaned) - 4) + cleaned[-2:]


def extract_plate(image=None) -> dict:
    return {"text": None, "confidence": 0.0, "masked": None,
            "status": "Unavailable: add a licensed plate model and EasyOCR"}
