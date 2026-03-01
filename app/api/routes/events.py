from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.schemas.event_schema import EventCreate, EventResponse
from app.services.event_service import EventService
from app.core.dependencies import get_current_user, require_role

router = APIRouter()

@router.post("/", response_model=EventResponse)
def create_event(
    data: EventCreate,
    db: Session = Depends(get_db),
    organizer = Depends(require_role("organizer"))
):
    return EventService.create_event(db, data, organizer.id)

@router.get("/", response_model=list[EventResponse])
def list_events(db: Session = Depends(get_db)):
    return EventService.list_events(db)