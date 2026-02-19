from typing import List
from hvac_monitoring_backend.application.dto.errors import ErrorDetailDTO, ErrorResponseDTO
from hvac_monitoring_backend.application.interfaces.room.create_room import CreateRoomInputDTO, CreateRoomOutputDTO, ICreateRoom
from hvac_monitoring_backend.application.repositories.room import RoomRepository
from hvac_monitoring_backend.domain.entities.room import Room



class CreateRoom(ICreateRoom):
    def __init__(self, room_repository: RoomRepository):
        self.room_repository = room_repository
    
    async def execute(self, request: CreateRoomInputDTO) -> CreateRoomOutputDTO | ErrorResponseDTO:
        
        errors: List[ErrorDetailDTO] = []

        if errors:
            return ErrorResponseDTO(errors=errors)
        
        room = Room(
            id=None,
            name=request.name,
            university_id=request.university_id,
        )

        saved = await self.room_repository.create(room)

        return CreateRoomOutputDTO(
            id=saved.id,
            name=saved.name,
            university_id=saved.university_id)