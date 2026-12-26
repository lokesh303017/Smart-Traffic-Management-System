from __future__ import annotations


def count_unique_tracks(track_history: dict[int, list[tuple[float, float]]]) -> dict[str, int]:
    return {"unique_vehicles": len(track_history)}


def count_detections(detections, line_y: int | None = None) -> dict[str, int]:
    counts: dict[str, int] = {}
    for detection in detections:
        counts[detection.class_name] = counts.get(detection.class_name, 0) + 1
    return counts
