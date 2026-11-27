"""SQLAlchemy models for US states and cities."""

from __future__ import annotations

from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class State(Base):
    __tablename__ = "states"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String, unique=True, index=True)
    abbreviation: Mapped[str] = mapped_column(String, unique=True, index=True)

    cities: Mapped[list[City]] = relationship(
        "City",
        back_populates="state",
        cascade="all, delete-orphan",
    )


class City(Base):
    __tablename__ = "cities"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String, index=True)
    state_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("states.id"))

    state: Mapped[State | None] = relationship("State", back_populates="cities")
