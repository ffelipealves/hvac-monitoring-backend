from fastapi import APIRouter, Body, Depends, Path
from typing import Annotated

from dependency_injector.wiring import Provide, inject
from hvac_monitoring_backend.application.dto.errors import ErrorDetailDTO, ErrorResponseDTO
from hvac_monitoring_backend.application.interfaces.air_conditioner.create_air_conditioner import CreateAirConditionerInputDTO, ICreateAirConditioner
from hvac_monitoring_backend.di import DependencyContainer
from hvac_monitoring_backend.users import get_current_tenant_id

router = APIRouter(
    prefix="/air_conditioners", 
    tags=["Air Conditioners"]
)


@router.post("/")
@inject
async def create(
    input: Annotated[CreateAirConditionerInputDTO, Body(embed=False)],
    university_id: int = Depends(get_current_tenant_id),
    container: DependencyContainer = Depends(Provide[DependencyContainer])
):
    usecase: ICreateAirConditioner = container.create_air_conditioner(
        air_conditioner_repository=container.air_conditioner_repository_factory(university_id=university_id)
    )

    create_air_conditioner_input_dto = CreateAirConditionerInputDTO(
        name=input.name,
        university_id=university_id,
        room_id=input.room_id
    )

    result = await usecase.execute(create_air_conditioner_input_dto)

    return result