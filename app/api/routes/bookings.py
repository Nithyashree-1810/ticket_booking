from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from uuid import UUID
from app.schemas.booking_schema import BookingCreate, BookingResponse
from app.services.booking_service import BookingService
from app.core.db import get_db
from app.core.dependencies import get_current_user

router = APIRouter()

@router.post("/", response_model=BookingResponse)
def create_booking(
    data: BookingCreate,
    db: Session = Depends(get_db),
    user = Depends(get_current_user)
):
    return BookingService.create_booking(db, user.id, data)

@router.put("/{booking_id}/confirm", response_model=BookingResponse)
def confirm_booking(
    booking_id: UUID,
    db: Session = Depends(get_db)
):
    return BookingService.confirm_booking(db, booking_id)

@router.delete("/{booking_id}")
def cancel_booking(
    booking_id: UUID,
    db: Session = Depends(get_db)
):
    BookingService.cancel_booking(db, booking_id)
    return {"message": "Booking cancelled"}