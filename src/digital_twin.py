from __future__ import annotations


def build_twin_layout(vehicle_count: int = 20) -> dict:
    return {"roads": 4, "lanes": 8, "vehicle_count": max(0, vehicle_count),
            "boundary": "Simulation only"}
