from hvac_monitoring_backend.domain.entities.air_conditioner import AirConditioner


class AirConditionerPresenter:
    @staticmethod
    def to_response(air_conditioner: AirConditioner) -> dict:
        return {
            "id": air_conditioner.id,
            "name": air_conditioner.name,
            "university_id": air_conditioner.university_id,
            "room_id": air_conditioner.room_id
        }