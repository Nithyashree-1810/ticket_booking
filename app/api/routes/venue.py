from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.schemas.venue_schema import VenueCreate, VenueUpdate, VenueResponse
from app.services.venue_service import VenueService
from app.core.dependencies import require_role

router = APIRouter(prefix="/venues", tags=["Venues"])

@router.post("/", response_model=VenueResponse)
def create_venue(
    payload: VenueCreate,
    db: Session = Depends(get_db),
    user=Depends(require_role("admin"))
):
    return VenueService.create_venue(db, payload.model_dump())

@router.get("/", response_model=list[VenueResponse])
def list_venues(db: Session = Depends(get_db)):
    return VenueService.list_venues(db)

@router.put("/{venue_id}", response_model=VenueResponse)
def update_venue(
    venue_id: str,
    payload: VenueUpdate,
    db: Session = Depends(get_db),
    user=Depends(require_role("admin"))
):
    return VenueService.update_venue(db, venue_id, payload.model_dump(exclude_none=True))

@router.delete("/{venue_id}")
def delete_venue(
    venue_id: str,
    db: Session = Depends(get_db),
    user=Depends(require_role("admin"))
):
    return VenueService.delete_venue(db, venue_id)