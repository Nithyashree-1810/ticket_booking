from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.seat import SeatStatus
from app.repositories.seat_repo import SeatRepository


class SeatService:

    @staticmethod
    def get_seats(db: Session, event_id):
        return SeatRepository.get_event_seats(db, event_id)

    @staticmethod
    def lock_seat(db: Session, event_id, seat_number):
        seat = SeatRepository.get_seat_by_number(db, event_id, seat_number)
        if not seat:
            raise HTTPException(404, "Seat not found")

        if seat.status != SeatStatus.available:
            raise HTTPException(400, "Seat not available")

        return SeatRepository.update_status(db, seat, SeatStatus.locked)

    @staticmethod
    def book_seat(db: Session, event_id, seat_number):
        seat = SeatRepository.get_seat_by_number(db, event_id, seat_number)
        return SeatRepository.update_status(db, seat, SeatStatus.booked)

    @staticmethod
    def release_seat(db: Session, event_id, seat_number):
        seat = SeatRepository.get_seat_by_number(db, event_id, seat_number)
        return SeatRepository.update_status(db, seat, SeatStatus.available)