from hvac_monitoring_backend.domain.exceptions.base import DomainException

class InvalidCnpjException(DomainException):
    """Exceção lanç'1ada quando o CNPJ é inválido."""
    def __init__(self, message: str = "CNPJ inválido"):
        super().__init__(message=message, field="cnpj", code="INVALID_CNPJ")