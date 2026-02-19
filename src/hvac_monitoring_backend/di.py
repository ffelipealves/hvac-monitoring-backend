from dependency_injector import containers, providers
from hvac_monitoring_backend.application.usecases.air_conditioner.create_air_conditioner import CreateAirConditioner
from hvac_monitoring_backend.infra.databases.sqlalchemy.connection import Session
from hvac_monitoring_backend.infra.databases.sqlalchemy.repositories.air_conditioner import AirConditionerDatabaseRepository


class DependencyContainer(containers.DeclarativeContainer):
    wiring_config = containers.WiringConfiguration(
        modules=[
            "hvac_monitoring_backend.infra.http.routers.air_conditioner",
            
            ]
        )

    session_factory = providers.Object(Session)

    # Repositories
    air_conditioner_repository_factory = providers.Factory(
        AirConditionerDatabaseRepository,
        session_factory=session_factory
    )


    # Use Cases

    create_air_conditioner = providers.Factory(CreateAirConditioner, air_conditioner_repository=air_conditioner_repository_factory)