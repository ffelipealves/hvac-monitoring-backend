from typing import List
from hvac_monitoring_backend.application.dto.errors import ErrorDetailDTO, ErrorResponseDTO
from hvac_monitoring_backend.application.interfaces.air_conditioner.create_air_conditioner import CreateAirConditionerInputDTO, CreateAirConditionerOutputDTO, ICreateAirConditioner
from hvac_monitoring_backend.application.repositories.air_conditioner import AirConditionerRepository
from hvac_monitoring_backend.domain.entities.air_conditioner import AirConditioner



class CreateAirConditioner(ICreateAirConditioner):
    def __init__(self, air_conditioner_repository: AirConditionerRepository):
        self.air_conditioner_repository = air_conditioner_repository
    
    async def execute(self, request: CreateAirConditionerInputDTO) -> CreateAirConditionerOutputDTO | ErrorResponseDTO:
        
        errors: List[ErrorDetailDTO] = []

        if errors:
            return ErrorResponseDTO(errors=errors)
        
        air_conditioner = AirConditioner(
            id=None,
            name=request.name,
            university_id=request.university_id,
            room_id=request.room_id
        )

        saved = await self.air_conditioner_repository.create(air_conditioner)

        return CreateAirConditionerOutputDTO(
            id=saved.id,
            name=saved.name,
            university_id=saved.university_id,
            room_id=saved.room_id)