from contextlib import asynccontextmanager

from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic_core import ValidationError
from hvac_monitoring_backend.di import DependencyContainer
from hvac_monitoring_backend.domain.exceptions.base import DomainException
from hvac_monitoring_backend.infra.databases.sqlalchemy.connection import init_database
from hvac_monitoring_backend.infra.http.exception_handlers import domain_exception_handler, generic_exception_handler, pydantic_validation_error_handler
from hvac_monitoring_backend.infra.http.routers import air_conditioner, monitoring_system, room, university

# from hvac_monitoring_backend.infra.databases.sqlalchemy.models.user import UserModel
# from hvac_monitoring_backend.infra.http.exception_handlers import domain_exception_handler, generic_exception_handler, pydantic_validation_error_handler
# from hvac_monitoring_backend.infra.http.routers import client, deployment, monitoring_system_version, payload, standard, test, threshold, user, water_system, monitoring_system

from hvac_monitoring_backend.users import (
    auth_backend,
    fastapi_users,
    current_active_user,
    UserRead,
    UserCreate,
    UserUpdate,
)

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_database()
    yield

def create_app() -> FastAPI:
    container = DependencyContainer()

    app = FastAPI(lifespan=lifespan)

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.add_exception_handler(DomainException, domain_exception_handler)
    app.add_exception_handler(ValidationError, pydantic_validation_error_handler)
    app.add_exception_handler(Exception, generic_exception_handler)

    app.container = container
    app.include_router(university.router)
    app.include_router(room.router)
    app.include_router(air_conditioner.router)
    # app.include_router(standard.router)
    # app.include_router(threshold.router)
    # app.include_router(user.router)
    app.include_router(monitoring_system.router)
    # app.include_router(monitoring_system_version.router)
    # app.include_router(deployment.router)
    # app.include_router(payload.router)

    app.include_router(fastapi_users.get_auth_router(auth_backend), prefix="/auth/jwt", tags=["auth"])
    app.include_router(fastapi_users.get_register_router(UserRead, UserCreate), prefix="/auth", tags=["auth"])
    app.include_router(fastapi_users.get_reset_password_router(), prefix="/auth", tags=["auth"])
    app.include_router(fastapi_users.get_verify_router(UserRead), prefix="/auth", tags=["auth"])
    app.include_router(fastapi_users.get_users_router(UserRead, UserUpdate), prefix="/users", tags=["users"])

    return app

app = create_app()