from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

from src.settings import REPORT_DIR


def export_csv(payload: dict, name: str) -> Path:
    rows = payload.get("rows")
    frame = pd.DataFrame(rows if isinstance(rows, list) else [payload])
    path = REPORT_DIR / f"{name}.csv"
    frame.to_csv(path, index=False)
    return path


def export_json(payload: dict, name: str) -> Path:
    path = REPORT_DIR / f"{name}.json"
    path.write_text(json.dumps(payload, indent=2, default=str), encoding="utf-8")
    return path


def export_pdf(title: str, payload: dict, name: str) -> Path:
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.pdfgen import canvas
    except ImportError as exc:
        raise RuntimeError("ReportLab is not installed.") from exc
    path = REPORT_DIR / f"{name}.pdf"
    pdf = canvas.Canvas(str(path), pagesize=A4)
    width, height = A4
    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(40, height - 50, title)
    pdf.setFont("Helvetica", 9)
    y = height - 75
    pdf.drawString(40, y, f"Generated: {datetime.now(timezone.utc).isoformat()}")
    y -= 25
    for key, value in payload.items():
        line = f"{key}: {value}"
        for part in str(line).splitlines():
            pdf.drawString(40, y, part[:110])
            y -= 14
            if y < 40:
                pdf.showPage()
                pdf.setFont("Helvetica", 9)
                y = height - 50
    pdf.save()
    return path
