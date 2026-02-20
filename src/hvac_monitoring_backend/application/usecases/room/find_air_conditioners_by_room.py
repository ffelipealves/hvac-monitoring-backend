from typing import List

from hvac_monitoring_backend.application.interfaces.room.find_air_conditioners_by_room import FindAirConditionersByRoomInputDTO, IFindAirConditionersByRoom
from hvac_monitoring_backend.domain.entities.air_conditioner import AirConditioner


class FindAirConditionersByRoom(IFindAirConditionersByRoom):
    def __init__(self, room_repository):
        self.room_repository = room_repository

    async def execute(self, request: FindAirConditionersByRoomInputDTO) -> List[AirConditioner]:
        
        result = await self.room_repository.find_air_conditioners(request.room_id)

        air_conditioners: List[AirConditioner] = []

        for ac in result:
            air_conditioners.append(
                AirConditioner(
                    id=ac.id,
                    name=ac.name,
                    university_id=ac.university_id,
                    room_id=ac.room_id
                )
            )

        
        return air_conditioners