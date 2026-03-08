"""Enrollment model."""

from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin


class EnrollmentStatus:
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"


class Enrollment(Base, TimestampMixin):
    """Student enrollment in a group."""

    __tablename__ = "enrollments"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    student_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
    )
    group_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("groups.id", ondelete="CASCADE"),
        nullable=False,
    )
    status: Mapped[str] = mapped_column(String(50), nullable=False, default=EnrollmentStatus.PENDING)

    student: Mapped["User"] = relationship(
        "User",
        back_populates="enrollments",
        foreign_keys=[student_id],
    )
    group: Mapped["Group"] = relationship("Group", back_populates="enrollments")
