from pydantic import BaseModel
from uuid import UUID

class SeatResponse(BaseModel):
    id: UUID
    event_id: UUID
    seat_number: str
    status: str

    class Config:
        orm_mode = True