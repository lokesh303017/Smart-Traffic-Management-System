from src.detector import ModelManager


def test_missing_model_status(tmp_path):
    status = ModelManager.status(tmp_path / "missing.pt")
    assert status["available"] is False
    assert "unavailable" in status["message"].lower()
