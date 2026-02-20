from hvac_monitoring_backend.application.dto.errors import ErrorDetailDTO, ErrorResponseDTO
from hvac_monitoring_backend.application.repositories.monitoring_system import MonitoringSystemRepository
from hvac_monitoring_backend.application.interfaces.monitoring_system.create_monitoring_system import CreateMonitoringSystemInputDTO, CreateMonitoringSystemOutputDTO, ICreateMonitoringSystem
from hvac_monitoring_backend.domain.entities.monitoring_system import MonitoringSystem

from dependency_injector.wiring import inject

class CreateMonitoringSystem(ICreateMonitoringSystem):

    def __init__(self, monitoring_system_repository: MonitoringSystemRepository):
        self.monitoring_system_repository = monitoring_system_repository

    async def execute(self, request: CreateMonitoringSystemInputDTO) -> CreateMonitoringSystemOutputDTO | ErrorResponseDTO:


        monitoring_system = MonitoringSystem(
            name=request.name,
            type=request.type,
            university_id=request.university_id
        )
      
        saved = await self.monitoring_system_repository.create(monitoring_system)

        return CreateMonitoringSystemOutputDTO(id=saved.id, name=saved.name, type=saved.type, university_id=saved.university_id)