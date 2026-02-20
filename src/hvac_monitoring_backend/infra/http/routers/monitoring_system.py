from fastapi import APIRouter, Body, Depends, Path
from typing import Annotated

from dependency_injector.wiring import Provide, inject
from hvac_monitoring_backend.application.dto.errors import ErrorDetailDTO, ErrorResponseDTO
from hvac_monitoring_backend.application.interfaces.monitoring_system.create_monitoring_system import CreateMonitoringSystemInputDTO, ICreateMonitoringSystem
from hvac_monitoring_backend.di import DependencyContainer
from hvac_monitoring_backend.users import get_current_tenant_id

router = APIRouter(
    prefix="/monitoring_systems", 
    tags=["Monitoring Systems"]
)


@router.post("/")
@inject
async def create(
    input: Annotated[CreateMonitoringSystemInputDTO, Body(embed=False)],
    university_id: int = Depends(get_current_tenant_id),
    container: DependencyContainer = Depends(Provide[DependencyContainer])
):
    usecase: ICreateMonitoringSystem = container.create_monitoring_system(
        monitoring_system_repository=container.monitoring_system_repository_factory(university_id=university_id)
    )

    create_monitoring_system_input_dto = CreateMonitoringSystemInputDTO(
        name=input.name,
        university_id=university_id,
        type=input.type
    )

    result = await usecase.execute(create_monitoring_system_input_dto)

    return result