from fastapi import APIRouter, Body, Depends, Path
from typing import Annotated

from dependency_injector.wiring import Provide, inject
from hvac_monitoring_backend.application.dto.errors import ErrorDetailDTO, ErrorResponseDTO
from hvac_monitoring_backend.application.interfaces.room.create_room import CreateRoomInputDTO, ICreateRoom
from hvac_monitoring_backend.application.interfaces.room.find_air_conditioners_by_room import FindAirConditionersByRoomInputDTO
from hvac_monitoring_backend.di import DependencyContainer
from hvac_monitoring_backend.users import get_current_tenant_id

router = APIRouter(
    prefix="/rooms", 
    tags=["Rooms"]
)


@router.post("/")
@inject
async def create(
    input: Annotated[CreateRoomInputDTO, Body(embed=False)],
    university_id: int = Depends(get_current_tenant_id),
    container: DependencyContainer = Depends(Provide[DependencyContainer])
):
    usecase: ICreateRoom = container.create_room(
        room_repository=container.room_repository_factory(university_id=university_id)
    )

    create_room_input_dto = CreateRoomInputDTO(
        name=input.name,
        university_id=university_id
    )

    result = await usecase.execute(create_room_input_dto)

    return result

@router.get("/{room_id}/air-conditioners")
@inject
async def find_air_conditioners_by_room(
    input: Annotated[FindAirConditionersByRoomInputDTO, Depends()],
    university_id: int = Depends(get_current_tenant_id),
    container: DependencyContainer = Depends(Provide[DependencyContainer])
):
    usecase = container.find_air_conditioners_by_room(
        room_repository=container.room_repository_factory(university_id=university_id)
    )

    input_dto = FindAirConditionersByRoomInputDTO(room_id=input.room_id)

    result = await usecase.execute(input_dto)

    return result