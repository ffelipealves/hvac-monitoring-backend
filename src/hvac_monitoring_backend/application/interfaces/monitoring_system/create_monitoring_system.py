from abc import abstractmethod
from dataclasses import dataclass
from typing import Optional

from hvac_monitoring_backend.application.usecases.usecase import UseCase



@dataclass
class CreateMonitoringSystemInputDTO:
    name: str
    type: str
    university_id: int
    

@dataclass
class CreateMonitoringSystemOutputDTO:
    id: int
    name: str
    type: str
    university_id: int


# Interface específica para o caso de uso
class ICreateMonitoringSystem(UseCase[CreateMonitoringSystemInputDTO, CreateMonitoringSystemOutputDTO]):
    @abstractmethod
    async def execute(self, input: CreateMonitoringSystemInputDTO) -> CreateMonitoringSystemOutputDTO:
        ...
