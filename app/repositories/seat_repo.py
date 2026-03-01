from sqlalchemy.orm import Session
from app.models.seat import Seat, SeatStatus

class SeatRepository:

    @staticmethod
    def create_seat(db: Session, seat: Seat):
        db.add(seat)
        db.commit()
        db.refresh(seat)
        return seat

    @staticmethod
    def get_event_seats(db: Session, event_id):
        return db.query(Seat).filter(Seat.event_id == event_id).all()

    @staticmethod
    def get_seat_by_number(db: Session, event_id, seat_number):
        return db.query(Seat).filter(
            Seat.event_id == event_id,
            Seat.seat_number == seat_number
        ).first()

    @staticmethod
    def update_status(db: Session, seat: Seat, status: SeatStatus):
        seat.status = status
        db.commit()
        db.refresh(seat)
        return seat