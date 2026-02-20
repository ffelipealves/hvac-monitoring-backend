from pydantic import BaseModel, Field


class AirConditioner(BaseModel):
    id: int | None = Field(default=None)
    name: str
    university_id: int
    room_id: int