from __future__ import annotations


def compare_routes(distance_km: float, congestion_factor: float = 1.0) -> dict:
    factor = max(1.0, congestion_factor)
    direct = distance_km * 1.0
    alternate = distance_km * 1.12
    return {"direct_time_minutes": round(direct * 2.0 * factor, 1),
            "alternate_time_minutes": round(alternate * 2.0, 1),
            "boundary": "Simulated estimate only"}
