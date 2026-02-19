from hvac_monitoring_backend.domain.entities.university import University

class UniversityPresenter:
    @staticmethod
    def to_response(client: University) -> dict:
        return {
            "id": client.id,
            "name": client.name,
            "cnpj": client.cnpj.value,
        }