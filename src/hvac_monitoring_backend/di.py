from dependency_injector import containers, providers
from hvac_monitoring_backend.application.usecases.air_conditioner.create_air_conditioner import CreateAirConditioner
from hvac_monitoring_backend.application.usecases.monitoring_system.create_monitoring_system import CreateMonitoringSystem
from hvac_monitoring_backend.application.usecases.room.create_room import CreateRoom
from hvac_monitoring_backend.application.usecases.room.find_air_conditioners_by_room import FindAirConditionersByRoom
from hvac_monitoring_backend.application.usecases.university.create_university import CreateUniversity
from hvac_monitoring_backend.infra.databases.sqlalchemy.connection import Session
from hvac_monitoring_backend.infra.databases.sqlalchemy.repositories.air_conditioner import AirConditionerDatabaseRepository
from hvac_monitoring_backend.infra.databases.sqlalchemy.repositories.monitoring_system import MonitoringSystemDatabaseRepository
from hvac_monitoring_backend.infra.databases.sqlalchemy.repositories.room import RoomDatabaseRepository
from hvac_monitoring_backend.infra.databases.sqlalchemy.repositories.university import UniversityDatabaseRepository


class DependencyContainer(containers.DeclarativeContainer):
    wiring_config = containers.WiringConfiguration(
        modules=[
            "hvac_monitoring_backend.infra.http.routers.air_conditioner",
            "hvac_monitoring_backend.infra.http.routers.university",
            "hvac_monitoring_backend.infra.http.routers.room",
            "hvac_monitoring_backend.infra.http.routers.monitoring_system",
            ]
        )

    session_factory = providers.Object(Session)

    # Repositories

    university_repository = providers.Singleton(
        UniversityDatabaseRepository,
        session_factory=session_factory
    )

    air_conditioner_repository_factory = providers.Factory(
        AirConditionerDatabaseRepository,
        session_factory=session_factory
    )

    monitoring_system_repository_factory = providers.Factory(
        MonitoringSystemDatabaseRepository,
        session_factory=session_factory
    )

    room_repository_factory = providers.Factory(
        RoomDatabaseRepository,
        session_factory=session_factory
    )

    
    


    # Use Cases

    # University
    create_university = providers.Factory(CreateUniversity, university_repository=university_repository)

    # Air Conditioner
    create_air_conditioner = providers.Factory(CreateAirConditioner, air_conditioner_repository=air_conditioner_repository_factory)

    # Monitoring System
    create_monitoring_system = providers.Factory(CreateMonitoringSystem, monitoring_system_repository=monitoring_system_repository_factory)

    # Room
    create_room = providers.Factory(CreateRoom, room_repository=room_repository_factory)
    find_air_conditioners_by_room = providers.Factory(FindAirConditionersByRoom, room_repository=room_repository_factory)