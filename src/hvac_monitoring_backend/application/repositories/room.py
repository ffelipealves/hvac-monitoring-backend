from abc import ABC, abstractmethod

from hvac_monitoring_backend.domain.entities.room import Room


class RoomRepository(ABC):
    @abstractmethod
    async def create(self, room: Room)-> Room:
        ...