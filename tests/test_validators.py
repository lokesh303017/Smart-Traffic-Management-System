from src.validators import validate_upload
import pytest


def test_valid_upload():
    assert validate_upload("road.mp4", 1024) == "road.mp4"


def test_rejected_extension():
    with pytest.raises(ValueError):
        validate_upload("road.exe", 1024)
