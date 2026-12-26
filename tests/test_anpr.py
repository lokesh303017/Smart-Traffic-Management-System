from src.anpr import mask_plate


def test_plate_masking():
    masked = mask_plate("ABC123")
    assert masked.startswith("AB")
    assert masked.endswith("23")
    assert "*" in masked
