import hashlib
from types import SimpleNamespace

import pytest
from streamlit.errors import StreamlitSecretNotFoundError

import src.authentication as authentication
from src.authentication import hash_password, verify_password


def test_password_round_trip():
    stored = hash_password("long-unique-password")
    assert verify_password("long-unique-password", stored)
    assert not verify_password("wrong-password", stored)


def test_short_password_rejected():
    with pytest.raises(ValueError):
        hash_password("short")


def test_configured_value_prefers_environment(monkeypatch):
    monkeypatch.setenv("TRAFFIC_ADMIN_PASSWORD", "environment-password")
    monkeypatch.setattr(
        authentication,
        "st",
        SimpleNamespace(secrets={"TRAFFIC_ADMIN_PASSWORD": "cloud-password"}),
    )

    assert authentication._configured_value("TRAFFIC_ADMIN_PASSWORD") == "environment-password"


def test_configured_value_falls_back_to_streamlit_secrets(monkeypatch):
    monkeypatch.delenv("TRAFFIC_ADMIN_PASSWORD", raising=False)
    monkeypatch.setattr(
        authentication,
        "st",
        SimpleNamespace(secrets={"TRAFFIC_ADMIN_PASSWORD": "cloud-password"}),
    )

    assert authentication._configured_value("TRAFFIC_ADMIN_PASSWORD") == "cloud-password"


def test_configured_value_uses_secrets_when_environment_value_is_empty(monkeypatch):
    monkeypatch.setenv("TRAFFIC_ADMIN_PASSWORD", "")
    monkeypatch.setattr(
        authentication,
        "st",
        SimpleNamespace(secrets={"TRAFFIC_ADMIN_PASSWORD": "cloud-password"}),
    )

    assert authentication._configured_value("TRAFFIC_ADMIN_PASSWORD") == "cloud-password"


def test_configured_value_handles_missing_local_secrets_file(monkeypatch):
    class MissingSecrets:
        @staticmethod
        def get(name, default):
            raise StreamlitSecretNotFoundError("No secrets file")

    monkeypatch.delenv("TRAFFIC_ADMIN_PASSWORD", raising=False)
    monkeypatch.setattr(authentication, "st", SimpleNamespace(secrets=MissingSecrets()))

    assert authentication._configured_value("TRAFFIC_ADMIN_PASSWORD", "fallback") == "fallback"
