from fastapi import APIRouter, Depends,HTTPException
from sqlalchemy.orm import Session
from uuid import UUID
from app.services.seat_service import SeatService
from app.core.db import get_db
from app.schemas.seat_schema import SeatResponse
from app.core.seat_lock import lock_seat,unlock_seat,is_seat_locked

router = APIRouter()

@router.get("/{event_id}", response_model=list[SeatResponse])
def get_seats(event_id: UUID, db: Session = Depends(get_db)):
    return SeatService.get_seats(db, event_id)

@router.put("/{event_id}/{seat_number}/lock")
def lock_seat(event_id: UUID, seat_number: str, db: Session = Depends(get_db)):
    return SeatService.lock_seat(db, event_id, seat_number)

@router.post("/seats/{seat_id}/lock")
def lock(seat_id: str, user_id: str):
    if is_seat_locked(seat_id):
        raise HTTPException(status_code=409, detail="Seat already locked")
    if lock_seat(seat_id, user_id):
        return {"message": "Seat locked"}
    raise HTTPException(status_code=500, detail="Failed to lock seat")


@router.post("/seats/{seat_id}/unlock")
def unlock(seat_id: str, user_id: str):
    if unlock_seat(seat_id, user_id):
        return {"message": "Seat unlocked"}
    raise HTTPException(status_code=400, detail="Seat not locked by this user")