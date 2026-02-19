from hvac_monitoring_backend.domain.entities.room import Room
from hvac_monitoring_backend.infra.databases.sqlalchemy.models.room import RoomModel


class RoomAdapter:
    @staticmethod
    def entity_to_model(entity: Room) -> RoomModel:
        return RoomModel(
            id=entity.id,
            name=entity.name,
            university_id=entity.university_id
        )

    @staticmethod
    def model_to_entity(model: RoomModel) -> Room:
        return Room(
            id=model.id,
            name=model.name,
            university_id=model.university_id
        )
