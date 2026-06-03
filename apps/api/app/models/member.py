from sqlalchemy import Boolean, DateTime, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.db.session import Base


class Member(Base):
    __tablename__ = "members"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    full_name: Mapped[str] = mapped_column(String(255), index=True)
    email: Mapped[str | None] = mapped_column(String(255), unique=True, nullable=True)
    skill_area: Mapped[str | None] = mapped_column(String(255), nullable=True)
    outreach_interest: Mapped[str | None] = mapped_column(String(255), nullable=True)
    ministry_business_category: Mapped[str | None] = mapped_column(String(255), nullable=True)
    location_community_served: Mapped[str | None] = mapped_column(String(255), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[str] = mapped_column(DateTime(timezone=True), server_default=func.now())
