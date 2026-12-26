from __future__ import annotations

from pathlib import Path
from typing import Callable


def probe_video(path: str | Path) -> dict:
    try:
        import cv2
        capture = cv2.VideoCapture(str(path))
        if not capture.isOpened():
            return {"available": False, "error": "The video could not be opened."}
        fps = float(capture.get(cv2.CAP_PROP_FPS) or 0)
        frames = int(capture.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
        width = int(capture.get(cv2.CAP_PROP_FRAME_WIDTH) or 0)
        height = int(capture.get(cv2.CAP_PROP_FRAME_HEIGHT) or 0)
        capture.release()
        return {"available": True, "fps": fps, "frames": frames, "width": width,
                "height": height, "duration_seconds": round(frames / fps, 2) if fps else 0}
    except ImportError:
        return {"available": False, "error": "OpenCV is not installed."}


def process_recorded_video(
    path: str | Path,
    model_path: str | Path,
    output_path: str | Path,
    confidence: float = 0.35,
    frame_stride: int = 3,
    progress_callback: Callable[[float, str], None] | None = None,
) -> dict:
    try:
        import cv2
    except ImportError as exc:
        raise RuntimeError("OpenCV is not installed.") from exc

    from src.detector import ModelManager

    model = ModelManager.load(model_path)
    capture = cv2.VideoCapture(str(path))
    if not capture.isOpened():
        raise ValueError("The recorded video could not be opened.")

    fps = float(capture.get(cv2.CAP_PROP_FPS) or 25)
    width = int(capture.get(cv2.CAP_PROP_FRAME_WIDTH) or 0)
    height = int(capture.get(cv2.CAP_PROP_FRAME_HEIGHT) or 0)
    total = int(capture.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    writer = cv2.VideoWriter(
        str(output_path),
        cv2.VideoWriter_fourcc(*"mp4v"),
        max(1.0, fps / max(1, frame_stride)),
        (width, height),
    )
    if not writer.isOpened():
        capture.release()
        raise RuntimeError("The annotated MP4 output could not be initialized.")

    counts: dict[str, int] = {}
    processed_frames = 0
    frame_index = 0
    try:
        while True:
            ok, frame = capture.read()
            if not ok:
                break
            if frame_index % max(1, frame_stride) == 0:
                results = model.predict(frame, conf=confidence, imgsz=960, verbose=False)
                if results:
                    annotated = results[0].plot()
                    for box in results[0].boxes:
                        cls_id = int(box.cls.item())
                        name = str(results[0].names.get(cls_id, "")).lower()
                        alias = {
                            "motorbike": "motorcycle",
                            "car": "car",
                            "bus": "bus",
                            "truck": "truck",
                            "bicycle": "bicycle",
                        }.get(name)
                        if alias:
                            counts[alias] = counts.get(alias, 0) + 1
                    processed_frames += 1
                    writer.write(annotated)
                else:
                    writer.write(frame)
            frame_index += 1
            if progress_callback and total > 0:
                progress_callback(min(1.0, frame_index / total),
                                  f"Processed frame {frame_index} of {total}")
    finally:
        capture.release()
        writer.release()

    if progress_callback:
        progress_callback(1.0, "Processing complete")
    return {
        "source": str(path),
        "output": str(output_path),
        "fps": fps,
        "processed_frames": processed_frames,
        "source_frames": frame_index,
        "frame_stride": frame_stride,
        "counts": counts,
        "confidence": confidence,
    }
