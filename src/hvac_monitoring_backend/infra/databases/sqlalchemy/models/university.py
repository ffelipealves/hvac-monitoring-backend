from datetime import datetime
from decimal import Decimal

from sqlalchemy import CheckConstraint, DateTime, Integer, Numeric, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base


class UniversityModel(Base):
    __tablename__ = 'universities'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    cnpj: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)

    air_conditioners: Mapped[list["AirConditionerModel"]] = relationship(back_populates="university")
   