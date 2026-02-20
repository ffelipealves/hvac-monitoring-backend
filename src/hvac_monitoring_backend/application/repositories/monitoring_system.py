from abc import ABC, abstractmethod

from hvac_monitoring_backend.domain.entities.monitoring_system import MonitoringSystem


class MonitoringSystemRepository(ABC):
    @abstractmethod
    async def create(self, monitoring_system: MonitoringSystem) -> MonitoringSystem:
        ...