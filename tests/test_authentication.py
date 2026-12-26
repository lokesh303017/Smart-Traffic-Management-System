import hashlib
from src.authentication import hash_password, verify_password


def test_password_round_trip():
    stored = hash_password("long-unique-password")
    assert verify_password("long-unique-password", stored)
    assert not verify_password("wrong-password", stored)


def test_short_password_rejected():
    try:
        hash_password("short")
        assert False
    except ValueError:
        assert True
