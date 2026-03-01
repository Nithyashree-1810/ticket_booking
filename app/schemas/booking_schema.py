from pydantic import BaseModel
from uuid import UUID
from typing import List
from pydantic import ConfigDict

class BookingCreate(BaseModel):
    event_id: UUID
    seat_numbers: List[str]

class BookingResponse(BaseModel):
    id: UUID
    user_id: UUID
    event_id: UUID
    status: str

model_config = ConfigDict(from_attributes=True)