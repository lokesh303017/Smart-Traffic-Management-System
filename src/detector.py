from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


VEHICLE_CLASSES = {
    "car": "car", "bus": "bus", "truck": "truck",
    "motorbike": "motorcycle", "motorcycle": "motorcycle",
    "bicycle": "bicycle",
}


@dataclass
class Detection:
    track_id: int | None
    class_name: str
    confidence: float
    box: tuple[float, float, float, float]


class ModelManager:
    _model = None
    _model_path: str | None = None

    @classmethod
    def status(cls, model_path: str | Path) -> dict:
        path = Path(model_path)
        return {
            "available": path.is_file(),
            "path": str(path),
            "message": "Licensed model weights are available." if path.is_file()
            else "YOLO inference is unavailable: configure a licensed model weight file.",
        }

    @classmethod
    def load(cls, model_path: str | Path, device: str = "cpu"):
        from src.settings import MODEL_PATH
        path = Path(model_path)
        if not path.is_file():
            raise FileNotFoundError(
                f"No model weights at {path}. Install a licensed Ultralytics-compatible .pt file."
            )
        if cls._model is not None and cls._model_path == str(path):
            return cls._model
        try:
            from ultralytics import YOLO
        except ImportError as exc:
            raise RuntimeError("Ultralytics is not installed.") from exc
        cls._model = YOLO(str(path))
        cls._model.to(device)
        cls._model_path = str(path)
        return cls._model


def normalize_vehicle_detections(results: Iterable) -> list[Detection]:
    detections: list[Detection] = []
    for result in results:
        names = getattr(result, "names", {})
        boxes = getattr(result, "boxes", None)
        if boxes is None:
            continue
        for box in boxes:
            cls_id = int(box.cls.item())
            raw_name = names.get(cls_id, str(cls_id)).lower()
            vehicle_name = VEHICLE_CLASSES.get(raw_name)
            if vehicle_name:
                xyxy = box.xyxy[0].tolist()
                detections.append(Detection(
                    track_id=None,
                    class_name=vehicle_name,
                    confidence=float(box.conf.item()),
                    box=(float(xyxy[0]), float(xyxy[1]), float(xyxy[2]), float(xyxy[3]),
                         ),
                ))
    return detections


def detect_image(model_path, image, confidence: float = 0.35, device: str = "cpu") -> list[Detection]:
    model = ModelManager.load(model_path, device)
    results = model.predict(image, conf=confidence, imgsz=960, verbose=False)
    return normalize_vehicle_detections(results)
