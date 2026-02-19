from pydantic import BaseModel, Field, field_validator
from validate_docbr import CNPJ as CnpjValidator

from hvac_monitoring_backend.domain.exceptions.cnpj import InvalidCnpjException

class Cnpj(BaseModel):
    value: str

    @field_validator("value")
    @classmethod
    def validate_cnpj(cls, v: str) -> str:
        validator = CnpjValidator()
        
        if v in [c * 14 for c in "0123456789"]:
            raise InvalidCnpjException("CNPJ inválido: sequência repetida")

        if not validator.validate(v):
            raise InvalidCnpjException("CNPJ inválido")
        return v
    
    def __str__(self):
        return self.value

    model_config = {
        "frozen": True  # imutável -> característica de Value Object
    }
