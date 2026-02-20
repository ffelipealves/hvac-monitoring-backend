from abc import ABC, abstractmethod
from typing import List

from hvac_monitoring_backend.domain.entities.air_conditioner import AirConditioner
from hvac_monitoring_backend.domain.entities.room import Room


class RoomRepository(ABC):
    @abstractmethod
    async def create(self, room: Room)-> Room:
        ...

    @abstractmethod
    async def find_air_conditioners(self, room_id: int) -> List[AirConditioner]:
        ...