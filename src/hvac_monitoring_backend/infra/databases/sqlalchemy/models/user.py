from fastapi_users_db_sqlalchemy import SQLAlchemyBaseUserTable
from sqlalchemy.orm import Mapped, mapped_column, relationship, declared_attr
from sqlalchemy import Float, ForeignKey, String, Integer


from hvac_monitoring_backend.infra.databases.sqlalchemy.models.base import Base
from hvac_monitoring_backend.infra.databases.sqlalchemy.models.role import RoleModel

from hvac_monitoring_backend.infra.databases.sqlalchemy.models.user_roles import user_roles_table

class UserModel(SQLAlchemyBaseUserTable[int], Base):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    university_id: Mapped[int] = mapped_column(ForeignKey("universities.id"), index=True, nullable=False)

    roles: Mapped[list[RoleModel]] = relationship(
        "RoleModel",
        secondary=user_roles_table,
        back_populates="users",
        lazy="joined",
    )