from __future__ import annotations


def detect_emergency_candidates(detections: list) -> list[dict]:
    emergency_names = {"ambulance", "fire truck", "fire_truck"}
    return [{"class_name": d.class_name, "confidence": d.confidence,
             "review_status": "experimental prediction"}
            for d in detections if d.class_name.lower() in emergency_names]
