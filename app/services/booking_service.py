from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.booking import Booking, BookingStatus
from app.repositories.booking_repo import BookingRepository
from app.services.seat_service import SeatService


class BookingService:

    @staticmethod
    def create_booking(db: Session, user_id, data):
        # Lock all seats first
        for seat in data.seat_numbers:
            SeatService.lock_seat(db, data.event_id, seat)

        booking = Booking(
            user_id=user_id,
            event_id=data.event_id,
            status=BookingStatus.pending
        )
        booking = BookingRepository.create_booking(db, booking)
        return booking

    @staticmethod
    def confirm_booking(db: Session, booking_id):
        booking = BookingRepository.get_booking(db, booking_id)
        if not booking:
            raise HTTPException(404, "Booking not found")

        BookingRepository.update_status(db, booking, BookingStatus.confirmed)

        # Mark seats booked
        seats = []  # seats retrieved from seat numbers (future enhancement)

        return booking

    @staticmethod
    def cancel_booking(db: Session, booking_id):
        booking = BookingRepository.get_booking(db, booking_id)
        if not booking:
            raise HTTPException(404, "Booking not found")

        BookingRepository.update_status(db, booking, BookingStatus.cancelled)
        return True