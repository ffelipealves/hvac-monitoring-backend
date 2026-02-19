from pydantic import BaseModel, Field

from hvac_monitoring_backend.domain.vo.cnpj import Cnpj


class University(BaseModel):
    id: int | None = Field(default=None)
    name: str
    cnpj: Cnpj