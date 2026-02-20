from pydantic import BaseModel, Field


class MonitoringSystem(BaseModel):
    id: int | None = Field(default=None)
    name: str
    university_id: int
    type: str