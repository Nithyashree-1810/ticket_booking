from sqlalchemy.orm import Session
from app.models.payment import Payment

class PaymentRepository:

    @staticmethod
    def create_payment(db: Session, payment: Payment):
        db.add(payment)
        db.commit()
        db.refresh(payment)
        return payment

    @staticmethod
    def get_payment(db: Session, payment_id):
        return db.query(Payment).filter(Payment.id == payment_id).first()

    @staticmethod
    def get_bookings_payments(db: Session, booking_id):
        return db.query(Payment).filter(Payment.booking_id == booking_id).all()