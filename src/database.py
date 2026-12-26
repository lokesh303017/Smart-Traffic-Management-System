"""SQLite persistence. Tables hold JSON payloads for evolving analysis records."""
from __future__ import annotations

from datetime import datetime, timezone
import json
from pathlib import Path
from sqlalchemy import Boolean, DateTime, ForeignKey, String, Text, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker

from src.settings import DATABASE_URL


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(80), unique=True, index=True)
    password_hash: Mapped[str] = mapped_column(String(256))
    role: Mapped[str] = mapped_column(String(20), default="analyst")
    active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)


class Record(Base):
    """Typed general record table for camera/session/detection and analytics entities."""
    __tablename__ = "records"
    id: Mapped[int] = mapped_column(primary_key=True)
    kind: Mapped[str] = mapped_column(String(40), index=True)
    owner_id: Mapped[int | None] = mapped_column(ForeignKey("users.id"), nullable=True)
    label: Mapped[str] = mapped_column(String(180), default="")
    payload: Mapped[str] = mapped_column(Text, default="{}")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow, index=True)


class ActivityLog(Base):
    __tablename__ = "activity_logs"
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(80))
    action: Mapped[str] = mapped_column(String(120))
    details: Mapped[str] = mapped_column(Text, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)


if DATABASE_URL.startswith("sqlite:///"):
    database_path = DATABASE_URL.removeprefix("sqlite:///")
    if database_path and not database_path.startswith(":"):
        Path(database_path).expanduser().parent.mkdir(parents=True, exist_ok=True)

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {})
SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)


def init_db() -> None:
    Base.metadata.create_all(engine)


def add_record(kind: str, payload: dict, label: str = "", owner_id: int | None = None) -> int:
    import json
    with SessionLocal() as db:
        row = Record(kind=kind, label=label[:180], owner_id=owner_id, payload=json.dumps(payload, default=str))
        db.add(row)
        db.commit()
        return row.id


def list_records(kind: str | None = None, limit: int = 500) -> list[dict]:
    import json
    with SessionLocal() as db:
        query = db.query(Record)
        if kind:
            query = query.filter(Record.kind == kind)
        rows = query.order_by(Record.created_at.desc()).limit(max(1, min(limit, 5000))).all()
        return [{"id": r.id, "kind": r.kind, "label": r.label, "payload": json.loads(r.payload), "created_at": r.created_at} for r in rows]


def log_activity(username: str, action: str, details: str = "") -> None:
    with SessionLocal() as db:
        db.add(ActivityLog(username=username[:80], action=action[:120], details=details[:1000]))
        db.commit()