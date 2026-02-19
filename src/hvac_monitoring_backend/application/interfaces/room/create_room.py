from abc import abstractmethod
from dataclasses import dataclass

from hvac_monitoring_backend.application.usecases.usecase import UseCase


@dataclass
class CreateRoomInputDTO:
    name: str
    university_id: int


@dataclass
class CreateRoomOutputDTO:
    id: str
    name: str
    university_id: int


# Interface específica para o caso de uso
class ICreateRoom(UseCase[CreateRoomInputDTO, CreateRoomOutputDTO]):
    @abstractmethod
    async def execute(self, input: CreateRoomInputDTO) -> CreateRoomOutputDTO:
        ...
