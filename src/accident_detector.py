from __future__ import annotations

from math import hypot


def find_motion_candidates(history: dict[int, list[tuple[float, float]]]) -> list[dict]:
    candidates = []
    for track_id, points in history.items():
        if len(points) < 5:
            continue
        displacements = [hypot(b[0]-a[0], b[1]-a[1]) for a, b in zip(points, points[1:])]
        if max(displacements) > 25 and sum(displacements[-3:]) > 90:
            candidates.append({"track_id": track_id, "review_status": "requires human verification",
                               "reason": "Temporal motion pattern was unusual"})
    return candidates
