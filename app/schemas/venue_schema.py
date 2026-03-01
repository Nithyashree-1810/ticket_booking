from uuid import UUID
from pydantic import BaseModel

class VenueCreate(BaseModel):
    name: str
    location: str
    capacity: int

class VenueUpdate(BaseModel):
    name: str | None = None
    location: str | None = None
    capacity: int | None = None

class VenueResponse(BaseModel):
    id: UUID
    name: str
    location: str
    capacity: int

    class Config:
        from_attributes = True