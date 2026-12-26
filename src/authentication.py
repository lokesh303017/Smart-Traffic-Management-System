"""Password hashing and minimal account provisioning using scrypt."""
from __future__ import annotations

import hashlib
import hmac
import os
import secrets

import streamlit as st
from streamlit.errors import StreamlitSecretNotFoundError
from sqlalchemy import select
from src.database import SessionLocal, User, init_db, log_activity


def _configured_value(name: str, default: str = "") -> str:
    value = os.getenv(name)
    if value:
        return value
    try:
        value = st.secrets.get(name, default)
    except StreamlitSecretNotFoundError:
        return default
    if value is None:
        return default
    if not isinstance(value, str):
        raise ValueError(f"{name} must be a string.")
    return value


def hash_password(password: str) -> str:
    if len(password) < 12:
        raise ValueError("Password must contain at least 12 characters.")
    salt = secrets.token_bytes(16)
    digest = hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1)
    return f"scrypt${salt.hex()}${digest.hex()}"


def verify_password(password: str, stored: str) -> bool:
    try:
        scheme, salt_hex, digest_hex = stored.split("$", 2)
        if scheme != "scrypt":
            return False
        digest = hashlib.scrypt(password.encode(), salt=bytes.fromhex(salt_hex), n=2**14, r=8, p=1)
        return hmac.compare_digest(digest.hex(), digest_hex)
    except (ValueError, TypeError):
        return False


def provision_admin() -> None:
    init_db()
    username = _configured_value("TRAFFIC_ADMIN_USERNAME", "admin").strip()
    password = _configured_value("TRAFFIC_ADMIN_PASSWORD")
    if not username or len(username) > 80:
        raise ValueError("TRAFFIC_ADMIN_USERNAME must contain 1 to 80 characters.")
    if len(password) < 12:
        raise ValueError(
            "TRAFFIC_ADMIN_PASSWORD must contain at least 12 characters. "
            "Set it in .env or Streamlit Community Cloud app Settings > Secrets, then restart."
        )
    with SessionLocal() as db:
        existing = db.scalar(select(User).where(User.username == username))
        if existing is not None:
            existing.password_hash = hash_password(password)
            existing.role = "admin"
            existing.active = True
            db.commit()
            return
        db.add(User(username=username, password_hash=hash_password(password), role="admin"))
        db.commit()


def create_first_admin(username: str, password: str) -> None:
    init_db()
    username = username.strip()
    if not username or len(username) > 80:
        raise ValueError("Provide a valid username.")
    with SessionLocal() as db:
        if db.scalar(select(User.id).limit(1)) is not None:
            raise ValueError("An account already exists; contact an administrator.")
        db.add(User(username=username.strip(), password_hash=hash_password(password), role="admin"))
        db.commit()


def authenticate(username: str, password: str) -> dict | None:
    with SessionLocal() as db:
        user = db.scalar(select(User).where(User.username == username.strip(), User.active.is_(True)))
        if user and verify_password(password, user.password_hash):
            log_activity(user.username, "login")
            return {"id": user.id, "username": user.username, "role": user.role}
    return None


def create_user(username: str, password: str, role: str = "analyst") -> None:
    if role not in {"admin", "analyst"} or not username.strip() or len(username) > 80:
        raise ValueError("Provide a valid username and admin/analyst role.")
    with SessionLocal() as db:
        if db.scalar(select(User.id).where(User.username == username.strip())):
            raise ValueError("Username already exists.")
        db.add(User(username=username.strip(), password_hash=hash_password(password), role=role))
        db.commit()