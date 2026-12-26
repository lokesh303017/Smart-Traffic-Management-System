from src.density_analyzer import calculate_density
from src.detector import Detection


def test_density_level():
    detections = [Detection(None, "car", 0.9, (0, 0, 100, 100))]
    result = calculate_density(detections, 1000)
    assert result["level"] in {"Low", "Moderate", "High"}
