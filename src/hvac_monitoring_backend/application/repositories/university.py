from abc import ABC, abstractmethod

from hvac_monitoring_backend.domain.entities.university import University


class UniversityRepository(ABC):
    @abstractmethod
    async def create(self, university: University) -> University:
        ...