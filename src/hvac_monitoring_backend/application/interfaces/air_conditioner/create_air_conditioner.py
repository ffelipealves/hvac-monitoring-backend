from abc import abstractmethod
from dataclasses import dataclass
from hvac_monitoring_backend.application.usecases.usecase import UseCase

@dataclass
class CreateAirConditionerInputDTO:
    name: str
    university_id: int
    room_id: int

@dataclass
class CreateAirConditionerOutputDTO:
    id: int
    name: str
    university_id: int
    room_id: int

class ICreateAirConditioner(UseCase[CreateAirConditionerInputDTO, CreateAirConditionerOutputDTO]):
    @abstractmethod
    async def execute(self, input: CreateAirConditionerInputDTO) -> CreateAirConditionerOutputDTO:
        ...