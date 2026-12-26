from __future__ import annotations

from pathlib import Path

from src.settings import UPLOAD_DIR


ALLOWED_VIDEO_EXTENSIONS = {"mp4", "avi", "mov"}
ALLOWED_IMAGE_EXTENSIONS = {"jpg", "jpeg", "png", "bmp", "webp"}


def validate_upload(filename: str, size_bytes: int, max_mb: int = 500) -> str:
    name = Path(filename).name
    suffix = Path(name).suffix.lower().lstrip(".")
    if not suffix:
        raise ValueError("File has no extension.")
    if suffix not in ALLOWED_VIDEO_EXTENSIONS | ALLOWED_IMAGE_EXTENSIONS:
        raise ValueError("Unsupported file type.")
    if size_bytes <= 0:
        raise ValueError("File is empty.")
    if size_bytes > max_mb * 1024 * 1024:
        raise ValueError(f"File exceeds the {max_mb} MB upload limit.")
    return name


def safe_destination(filename: str) -> Path:
    name = Path(filename).name
    suffix = Path(name).suffix.lower().lstrip(".")
    if suffix not in ALLOWED_VIDEO_EXTENSIONS | ALLOWED_IMAGE_EXTENSIONS:
        raise ValueError("Unsupported file type.")
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    return UPLOAD_DIR / name
