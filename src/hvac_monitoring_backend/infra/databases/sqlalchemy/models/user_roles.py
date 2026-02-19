from typing import List
from sqlalchemy.orm import Mapped, mapped_column, relationship, declared_attr
from sqlalchemy import Column, Float, ForeignKey, String, Integer, Table

from hvac_monitoring_backend.infra.databases.sqlalchemy.models.base import Base
from hvac_monitoring_backend.infra.databases.sqlalchemy.models.tenant_base import TenantBase

user_roles_table = Table(
    "user_roles",
    Base.metadata,
    Column("user_id", ForeignKey("user.id"), primary_key=True),
    Column("role_id", ForeignKey("roles.id"), primary_key=True),
)