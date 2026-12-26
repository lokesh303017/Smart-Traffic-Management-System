from __future__ import annotations


def calculate_density(detections, frame_area: int, low_max: float = 0.15,
                      moderate_max: float = 0.35) -> dict:
    if frame_area <= 0:
        return {"occupancy": 0.0, "level": "Unavailable"}
    occupied = sum(max(1.0, (b[2] - b[0]) * (b[3] - b[1])) for b in
                   (d.box for d in detections))
    occupancy = min(1.0, occupied / frame_area)
    level = "Low" if occupancy <= low_max else "Moderate" if occupancy <= moderate_max else "High"
    return {"occupancy": round(occupancy, 4), "level": level}
