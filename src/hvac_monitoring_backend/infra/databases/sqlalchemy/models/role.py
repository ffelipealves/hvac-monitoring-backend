from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from hvac_monitoring_backend.infra.databases.sqlalchemy.models.base import Base
from hvac_monitoring_backend.infra.databases.sqlalchemy.models.user_roles import user_roles_table

class RoleModel(Base):
    __tablename__ = "roles"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    description: Mapped[str] = mapped_column(String(255), nullable=True)

    users: Mapped[list["UserModel"]] = relationship(
        "UserModel",
        secondary=user_roles_table,
        back_populates="roles",
    )