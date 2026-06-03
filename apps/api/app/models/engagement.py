from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, Numeric, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column

from app.db.session import Base


class EngagementEvent(Base):
    __tablename__ = "engagement_events"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    member_id: Mapped[int | None] = mapped_column(ForeignKey("members.id"), nullable=True)
    source: Mapped[str] = mapped_column(String(100), index=True)
    event_type: Mapped[str | None] = mapped_column(String(100), nullable=True)
    attendance_status: Mapped[str | None] = mapped_column(String(100), nullable=True)
    engagement_level: Mapped[str | None] = mapped_column(String(100), nullable=True)
    follow_up_needed: Mapped[bool] = mapped_column(Boolean, default=False)
    donation_amount: Mapped[float | None] = mapped_column(Numeric(10, 2), nullable=True)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    occurred_at: Mapped[str | None] = mapped_column(DateTime(timezone=True), nullable=True)
    created_at: Mapped[str] = mapped_column(DateTime(timezone=True), server_default=func.now())
