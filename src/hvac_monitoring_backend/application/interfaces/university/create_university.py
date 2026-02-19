from abc import abstractmethod
from dataclasses import dataclass

from hvac_monitoring_backend.application.usecases.usecase import UseCase


@dataclass
class CreateUniversityInputDTO:
    name: str
    cnpj: str


@dataclass
class CreateUniversityOutputDTO:
    id: str
    name: str
    cnpj: str


# Interface específica para o caso de uso
class ICreateUniversity(UseCase[CreateUniversityInputDTO, CreateUniversityOutputDTO]):
    @abstractmethod
    async def execute(self, input: CreateUniversityInputDTO) -> CreateUniversityOutputDTO:
        ...
