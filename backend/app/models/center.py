"""Center (learning center) model."""

from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin


class Center(Base, TimestampMixin):
    """Learning center organization."""

    __tablename__ = "centers"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    slug: Mapped[str] = mapped_column(String(100), unique=True, nullable=False, index=True)

    users: Mapped[list["User"]] = relationship("User", back_populates="center")
    groups: Mapped[list["Group"]] = relationship("Group", back_populates="center")
    products: Mapped[list["Product"]] = relationship("Product", back_populates="center")
