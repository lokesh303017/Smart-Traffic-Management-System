"""Centralized paths and environment-backed application settings."""
from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")
DATA_DIR = ROOT / "data"


def resolve_project_path(value: str, default: Path) -> Path:
    path = Path(value).expanduser()
    return path if path.is_absolute() else (ROOT / path).resolve()


UPLOAD_DIR = resolve_project_path(os.getenv("TRAFFIC_UPLOAD_DIR", "data/uploads"), DATA_DIR / "uploads")
OUTPUT_DIR = resolve_project_path(os.getenv("TRAFFIC_OUTPUT_DIR", "data/processed"), DATA_DIR / "processed")
REPORT_DIR = resolve_project_path(os.getenv("TRAFFIC_REPORT_DIR", "data/reports"), DATA_DIR / "reports")
MODEL_PATH = resolve_project_path(os.getenv("TRAFFIC_MODEL_PATH", "models/yolo-weights.pt"),
                                  ROOT / "models" / "yolo-weights.pt")

database_url = os.getenv("TRAFFIC_DATABASE_URL", f"sqlite:///{DATA_DIR / 'traffic.db'}")
if database_url.startswith("sqlite:///") and not database_url.startswith("sqlite:////"):
    relative_database = database_url.removeprefix("sqlite:///")
    database_path = resolve_project_path(relative_database, DATA_DIR / "traffic.db")
    DATABASE_URL = f"sqlite:///{database_path.as_posix()}"
else:
    DATABASE_URL = database_url
for directory in (UPLOAD_DIR, OUTPUT_DIR, REPORT_DIR):
    directory.mkdir(parents=True, exist_ok=True)