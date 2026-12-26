from __future__ import annotations


def compare_timings(fixed_seconds: int = 60, adaptive_seconds: int = 45) -> dict:
    return {
        "fixed_wait_seconds": fixed_seconds,
        "adaptive_wait_seconds": adaptive_seconds,
        "fixed_throughput": round(3600 / max(1, fixed_seconds)),
        "adaptive_throughput": round(3600 / max(1, adaptive_seconds)),
        "boundary": "No real signal controller is connected",
    }
