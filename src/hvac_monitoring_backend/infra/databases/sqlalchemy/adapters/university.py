from hvac_monitoring_backend.domain.entities.university import University
from hvac_monitoring_backend.domain.vo.cnpj import Cnpj
from hvac_monitoring_backend.infra.databases.sqlalchemy.models.university import UniversityModel


class UniversityAdapter:
    @staticmethod
    def entity_to_model(entity: University) -> UniversityModel:
        return UniversityModel(
            id=entity.id,
            name=entity.name,
            cnpj=entity.cnpj.value
        )

    @staticmethod
    def model_to_entity(model: UniversityModel) -> University:
        return University(
            id=model.id,
            name=model.name,
            cnpj=Cnpj(value=model.cnpj)
        )
