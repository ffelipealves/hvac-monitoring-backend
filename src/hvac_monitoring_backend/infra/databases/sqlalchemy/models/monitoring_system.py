from typing import List
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, String, Integer

from hvac_monitoring_backend.infra.databases.sqlalchemy.models.base import Base
from hvac_monitoring_backend.infra.databases.sqlalchemy.models.tenant_base import TenantBase

class MonitoringSystemModel(Base, TenantBase):
    __tablename__ = "monitoring_systems"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)

    name: Mapped[str] = mapped_column(String(20), nullable=False,)

    type: Mapped[str] = mapped_column(String(20), nullable=False)
