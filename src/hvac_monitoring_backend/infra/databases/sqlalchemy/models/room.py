from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship, declared_attr
from hvac_monitoring_backend.infra.databases.sqlalchemy.models.base import Base
from hvac_monitoring_backend.infra.databases.sqlalchemy.models.tenant_base import TenantBase


class RoomModel(Base, TenantBase):
    __tablename__ = "rooms"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String)
    air_conditioners = relationship(
        "AirConditionerModel",
        back_populates="room",
        cascade="all, delete-orphan",
    )