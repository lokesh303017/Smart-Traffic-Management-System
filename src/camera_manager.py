from __future__ import annotations

from src.database import add_record, list_records
from src.gis_manager import validate_coordinates


def add_camera(label: str, source: str, latitude: float | None = None,
               longitude: float | None = None) -> int:
    if not label.strip():
        raise ValueError("Camera label is required.")
    if latitude is not None or longitude is not None:
        if latitude is None or longitude is None:
            raise ValueError("Provide both latitude and longitude.")
        if not validate_coordinates(latitude, longitude):
            raise ValueError("Invalid GPS coordinates.")
    return add_record("camera", {"source": source, "latitude": latitude, "longitude": longitude},
                      label=label)


def cameras() -> list[dict]:
    return list_records("camera")
