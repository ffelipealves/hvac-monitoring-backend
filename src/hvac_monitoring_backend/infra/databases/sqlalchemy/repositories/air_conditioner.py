from hvac_monitoring_backend.application.repositories.air_conditioner import AirConditionerRepository
from sqlalchemy.exc import SQLAlchemyError

from hvac_monitoring_backend.domain.entities.air_conditioner import AirConditioner
from hvac_monitoring_backend.infra.databases.sqlalchemy.adapters.air_conditioner import AirConditionerAdapter



class AirConditionerDatabaseRepository(AirConditionerRepository):
    def __init__(self, session_factory, university_id:int):
        self._session_factory = session_factory
        self._university_id=university_id

    async def create(self, air_conditioner: AirConditioner) -> AirConditioner:
        async with self._session_factory() as session:
            try:

                air_conditioner_model = AirConditionerAdapter.entity_to_model(air_conditioner)

                session.add(air_conditioner_model)
                await session.commit()
                await session.refresh(air_conditioner_model)
                return AirConditionerAdapter.model_to_entity(air_conditioner_model)
            
            except SQLAlchemyError as e:
                await session.rollback()
                raise RuntimeError(f"Erro ao criar sistema de monitoramento: {e}")