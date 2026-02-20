from dataclasses import dataclass
from typing import List

from hvac_monitoring_backend.application.usecases.usecase import UseCase
from hvac_monitoring_backend.domain.entities.air_conditioner import AirConditioner


@dataclass  
class FindAirConditionersByRoomInputDTO:
    room_id: int

class IFindAirConditionersByRoom(UseCase[FindAirConditionersByRoomInputDTO, List[AirConditioner]]):
    async def execute(self, input: FindAirConditionersByRoomInputDTO) -> List[AirConditioner]:
        ...