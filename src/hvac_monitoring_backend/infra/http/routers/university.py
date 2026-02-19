
from fastapi import APIRouter, Body, Depends, Path, Query
from typing import Annotated, Dict, Optional
from dependency_injector.wiring import Provide, inject

from hvac_monitoring_backend.application.interfaces.university.create_university import CreateUniversityInputDTO, ICreateUniversity
from hvac_monitoring_backend.di import DependencyContainer

from hvac_monitoring_backend.users import require_role

router = APIRouter(
    prefix="/universities",
    tags=["universities"],
)

@router.post("/")
@inject
async def create(
    input: Annotated[CreateUniversityInputDTO, Body(embed=False)],
    create_university: ICreateUniversity = Depends(Provide[DependencyContainer.create_university]),
    # user=Depends(require_role("admin"))
):
    result = await create_university.execute(input)
    return result