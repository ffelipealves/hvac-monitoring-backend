from hvac_monitoring_backend.domain.entities.monitoring_system import MonitoringSystem
from hvac_monitoring_backend.infra.databases.sqlalchemy.models.monitoring_system import MonitoringSystemModel


class MonitoringSystemAdapter:
    @staticmethod
    def entity_to_model(entity: MonitoringSystem) -> MonitoringSystemModel:
        return MonitoringSystemModel(
            id=entity.id,
            name=entity.name,
            university_id=entity.university_id,
            type=entity.type
        )

    @staticmethod
    def model_to_entity(model: MonitoringSystemModel) -> MonitoringSystem:
        return MonitoringSystem(
            id=model.id,
            name=model.name,
            university_id=model.university_id,
            type=model.type
        )
