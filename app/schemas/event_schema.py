from pydantic import BaseModel
from datetime import datetime
from uuid import UUID

class EventCreate(BaseModel):
    title: str
    venue: str
    date: datetime
    total_seats: int

class EventResponse(EventCreate):
    id: UUID
    organizer_id: UUID

    class Config:
        orm_mode = True