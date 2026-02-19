from pydantic import BaseModel, Field


class Room(BaseModel):
    id: int | None = Field(default=None)
    name: str
    university_id: int