from collections.abc import AsyncGenerator
from decouple import config
from fastapi import Depends
from fastapi_users_db_sqlalchemy import SQLAlchemyUserDatabase
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.engine import URL
from sqlalchemy.orm import scoped_session

from hvac_monitoring_backend.infra.databases.sqlalchemy.models.base import Base
from hvac_monitoring_backend.infra.databases.sqlalchemy.models.user import UserModel
from hvac_monitoring_backend.infra.databases.sqlalchemy.models.role import RoleModel
from hvac_monitoring_backend.infra.databases.sqlalchemy.models.room import RoomModel
from hvac_monitoring_backend.infra.databases.sqlalchemy.models.university import UniversityModel
from hvac_monitoring_backend.infra.databases.sqlalchemy.models.air_conditioner import AirConditionerModel
from hvac_monitoring_backend.infra.databases.sqlalchemy.models.monitoring_system import MonitoringSystemModel
from hvac_monitoring_backend.infra.databases.sqlalchemy.models.tenant_base import TenantBase



url = URL.create(
    drivername=config("DATABASE_DRIVER"),
    username=config("DATABASE_USER"),
    password=config("DATABASE_PASSWORD"),
    host=config("DATABASE_HOST"),
    port=config("DATABASE_PORT"),
    database=config("DATABASE_TEST_NAME")
        if config("DEV_MODE").lower() == "true"
        else config("DATABASE_NAME"),
)


engine = create_async_engine(url, echo=False)
Session = async_sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)

async def init_database():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    if config("DEV_MODE") == "true":
        await seed_dev_data()
    else:
        await seed_prod_data()

async def seed_dev_data():
    async with Session() as session:
        # Adicione dados de exemplo para o modo de desenvolvimento
        pass

async def seed_prod_data():
    async with Session() as session:
        # Adicione dados de exemplo para o modo de produção
        pass

async def get_async_session() -> AsyncGenerator[AsyncSession, None]:
    async with Session() as session:
        yield session

async def get_user_db(session: AsyncSession = Depends(get_async_session)):
    yield SQLAlchemyUserDatabase(session, UserModel)