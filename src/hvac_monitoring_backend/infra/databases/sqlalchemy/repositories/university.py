from hvac_monitoring_backend.application.repositories.university import UniversityRepository
from hvac_monitoring_backend.domain.entities.university import University
from hvac_monitoring_backend.infra.databases.sqlalchemy.adapters.university import UniversityAdapter
from sqlalchemy.exc import SQLAlchemyError

class UniversityDatabaseRepository(UniversityRepository):
    def __init__(self, session_factory):
        self._session_factory = session_factory

    async def create(self, university: University) -> University:
        async with self._session_factory() as session:
            try:

                university_model = UniversityAdapter.entity_to_model(university)

                session.add(university_model)
                await session.commit()
                await session.refresh(university_model)
                return UniversityAdapter.model_to_entity(university_model)
            
            except SQLAlchemyError as e:
                await session.rollback()
                raise RuntimeError(f"Erro ao criar sistema de monitoramento: {e}")