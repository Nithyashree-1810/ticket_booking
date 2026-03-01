from sqlalchemy.orm import Session
from app.models.booking import Booking, BookingStatus

class BookingRepository:

    @staticmethod
    def create_booking(db: Session, booking: Booking):
        db.add(booking)
        db.commit()
        db.refresh(booking)
        return booking

    @staticmethod
    def get_booking(db: Session, booking_id):
        return db.query(Booking).filter(Booking.id == booking_id).first()

    @staticmethod
    def update_status(db: Session, booking: Booking, status: BookingStatus):
        booking.status = status
        db.commit()
        db.refresh(booking)
        return booking

    @staticmethod
    def list_user_bookings(db: Session, user_id):
        return db.query(Booking).filter(Booking.user_id == user_id).all()