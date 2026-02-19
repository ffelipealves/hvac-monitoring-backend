from abc import ABC,abstractmethod

from hvac_monitoring_backend.domain.entities.air_conditioner import AirConditioner


class AirConditionerRepository(ABC):

    @abstractmethod
    async def create(self, air_conditioner: AirConditioner) -> AirConditioner:
        ...