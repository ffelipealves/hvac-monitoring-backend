from hvac_monitoring_backend.domain.entities.air_conditioner import AirConditioner
from hvac_monitoring_backend.infra.databases.sqlalchemy.models.air_conditioner import AirConditionerModel


class AirConditionerAdapter:
    @staticmethod
    def entity_to_model(entity: AirConditioner) -> AirConditionerModel:
        return AirConditionerModel(
            id=entity.id,
            name=entity.name,
            university_id=entity.university_id,
            room_id=entity.room_id
        )

    @staticmethod
    def model_to_entity(model: AirConditionerModel) -> AirConditioner:
        return AirConditioner(
            id=model.id,
            name=model.name,
            university_id=model.university_id,
            room_id=model.room_id
        )
