from hvac_monitoring_backend.application.repositories.monitoring_system import MonitoringSystemRepository
from sqlalchemy.exc import SQLAlchemyError

from hvac_monitoring_backend.domain.entities.monitoring_system import MonitoringSystem
from hvac_monitoring_backend.infra.databases.sqlalchemy.adapters.monitoring_system import MonitoringSystemAdapter



class MonitoringSystemDatabaseRepository(MonitoringSystemRepository):
    def __init__(self, session_factory, university_id:int):
        self._session_factory = session_factory
        self._university_id=university_id

    async def create(self, monitoring_system: MonitoringSystem) -> MonitoringSystem:
        async with self._session_factory() as session:
            try:

                monitoring_system_model = MonitoringSystemAdapter.entity_to_model(monitoring_system)

                session.add(monitoring_system_model)
                await session.commit()
                await session.refresh(monitoring_system_model)
                return MonitoringSystemAdapter.model_to_entity(monitoring_system_model)
            
            except SQLAlchemyError as e:
                await session.rollback()
                raise RuntimeError(f"Erro ao criar sistema de monitoramento: {e}")