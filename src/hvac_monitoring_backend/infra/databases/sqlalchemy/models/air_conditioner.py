from typing import List
from sqlalchemy.orm import Mapped, mapped_column, relationship, declared_attr
from sqlalchemy import Float, String, Integer

from hvac_monitoring_backend.infra.databases.sqlalchemy.models.base import Base
from hvac_monitoring_backend.infra.databases.sqlalchemy.models.tenant_base import TenantBase


class AirConditionerModel(TenantBase, Base):
    __tablename__ = "air_conditioners"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String)

    @declared_attr
    def university(cls) -> Mapped["UniversityModel"]:
        return relationship("UniversityModel", back_populates="air_conditioners")

