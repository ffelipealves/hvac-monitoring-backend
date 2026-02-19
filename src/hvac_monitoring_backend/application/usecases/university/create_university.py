from typing import List

from pydantic import ValidationError
from hvac_monitoring_backend.application.dto.errors import ErrorDetailDTO, ErrorResponseDTO
from hvac_monitoring_backend.application.repositories.university import UniversityRepository
from hvac_monitoring_backend.application.interfaces.university.create_university import CreateUniversityInputDTO, CreateUniversityOutputDTO, ICreateUniversity
from hvac_monitoring_backend.domain.entities.university import University
from hvac_monitoring_backend.domain.vo.cnpj import Cnpj, InvalidCnpjException

class CreateUniversity(ICreateUniversity):
    def __init__(self, university_repository: UniversityRepository):
        self.university_repository = university_repository

    async def execute(self, request: CreateUniversityInputDTO) -> CreateUniversityOutputDTO | ErrorResponseDTO:
        errors: List[ErrorDetailDTO] = []

        # Validação dos VOs

        try:
            cnpj_vo = Cnpj(value=request.cnpj)
        except ValidationError as e:
            errors.append(ErrorDetailDTO(field="cnpj", message=str(e), code="INVALID_CNPJ"))
        except InvalidCnpjException as e:
            errors.append(ErrorDetailDTO(field="cnpj", message=str(e), code="INVALID_CNPJ"))

        # Retorna DTO de erro se houver algum problema
        if errors:
            return ErrorResponseDTO(errors=errors)

        # Criação e persistência do universitye
        university = University(name=request.name, cnpj=cnpj_vo)
        saved = await self.university_repository.create(university)

        return CreateUniversityOutputDTO(id=saved.id, name=saved.name, cnpj=str(saved.cnpj))