from datetime import datetime, timezone

from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime,
    JSON,
    Index
)

from app.database import Base


def utc_now():
    return datetime.now(timezone.utc)


class ExternalCustomer(Base):
    __tablename__ = "external_customers"

    id = Column(Integer, primary_key=True, index=True)
    external_id = Column(String(100), unique=True, nullable=False, index=True)
    name = Column(String(255), nullable=False)
    email = Column(String(255), nullable=False)
    company = Column(String(255), nullable=True)
    record_hash = Column(String(64), nullable=False)

    created_at = Column(DateTime(timezone=True), default=utc_now, nullable=False)
    updated_at = Column(DateTime(timezone=True), default=utc_now, onupdate=utc_now, nullable=False)
    last_synced_at = Column(DateTime(timezone=True), default=utc_now, nullable=False)


class DeadLetterRecord(Base):
    __tablename__ = "dead_letter_records"

    id = Column(Integer, primary_key=True, index=True)
    external_id = Column(String(100), nullable=True)
    payload = Column(JSON, nullable=False)
    error_message = Column(Text, nullable=False)
    status = Column(String(30), default="pending", nullable=False)
    retry_count = Column(Integer, default=0, nullable=False)
    created_at = Column(DateTime(timezone=True), default=utc_now, nullable=False)
    last_retry_at = Column(DateTime(timezone=True), nullable=True)


Index(
    "ix_dead_letter_status_created",
    DeadLetterRecord.status,
    DeadLetterRecord.created_at
)
