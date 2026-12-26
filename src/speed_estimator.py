from __future__ import annotations


def estimate_speed(points: list[tuple[float, float]], frame_times: list[float],
                   pixels_per_meter: float | None) -> float | None:
    if pixels_per_meter is None or pixels_per_meter <= 0 or len(points) < 2:
        return None
    if len(frame_times) != len(points) or frame_times[-1] <= frame_times[0]:
        return None
    px = ((points[-1][0] - points[0][0]) ** 2 + (points[-1][1] - points[0][1]) ** 2) ** 0.5
    meters = px / pixels_per_meter
    seconds = frame_times[-1] - frame_times[0]
    return round(meters / seconds * 3.6, 2)
