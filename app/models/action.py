from __future__ import annotations

import enum
from datetime import datetime

from sqlalchemy import DateTime, Enum, ForeignKey, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Priority(enum.Enum):
    low = "low"
    medium = "medium"
    high = "high"


class Status(enum.Enum):
    pending = "pending"
    done = "done"
    dismissed = "dismissed"


class Action(Base):
    __tablename__ = "actions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    signal_id: Mapped[int] = mapped_column(Integer, ForeignKey("signals.id"), nullable=False, index=True)
    body: Mapped[str] = mapped_column(Text, nullable=False)
    priority: Mapped[Priority] = mapped_column(
        Enum(Priority), nullable=False, default=Priority.medium
    )
    status: Mapped[Status] = mapped_column(
        Enum(Status), nullable=False, default=Status.pending
    )
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    signal: Mapped[Signal] = relationship("Signal", back_populates="actions")
    feedbacks: Mapped[list[Feedback]] = relationship(
        "Feedback", back_populates="action", cascade="all, delete-orphan"
    )
