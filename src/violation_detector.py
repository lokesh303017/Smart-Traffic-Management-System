from __future__ import annotations


def review_candidates(detections: list, stop_line_y: float | None = None) -> list[dict]:
    candidates = []
    if stop_line_y is None:
        return candidates
    for detection in detections:
        if detection.box[3] > stop_line_y:
            candidates.append({"class_name": detection.class_name,
                               "review_status": "requires human verification",
                               "evidence": "Candidate crossing stop line"})
    return candidates
