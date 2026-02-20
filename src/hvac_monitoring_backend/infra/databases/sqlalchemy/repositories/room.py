from hvac_monitoring_backend.application.repositories.room import RoomRepository
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import text

from hvac_monitoring_backend.domain.entities.room import Room
from hvac_monitoring_backend.infra.databases.sqlalchemy.adapters.room import RoomAdapter



class RoomDatabaseRepository(RoomRepository):
    def __init__(self, session_factory, university_id:int):
        self._session_factory = session_factory
        self._university_id=university_id

    async def create(self, room: Room) -> Room:
        async with self._session_factory() as session:
            try:

                room_model = RoomAdapter.entity_to_model(room)

                session.add(room_model)
                await session.commit()
                await session.refresh(room_model)
                return RoomAdapter.model_to_entity(room_model)
            
            except SQLAlchemyError as e:
                await session.rollback()
                raise RuntimeError(f"Erro ao criar sistema de monitoramento: {e}")
            

    async def find_air_conditioners(self, room_id: int):
        async with self._session_factory() as session:
            try:
                result = await session.execute(
                    text("""
                        SELECT ac.id, ac.name, ac.university_id, ac.room_id
                        FROM air_conditioners ac
                        WHERE ac.room_id = :room_id
                        AND ac.university_id = :university_id
                    """),
                    {
                        "room_id": room_id,
                        "university_id": self._university_id
                    }
                )

                return result.fetchall()

            except SQLAlchemyError as e:
                raise RuntimeError(f"Erro ao buscar sistemas de monitoramento: {e}")