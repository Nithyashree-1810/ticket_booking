from sqlalchemy.orm import Session
from app.models.payment import Payment, PaymentStatus
from app.repositories.payment_repo import PaymentRepository
from app.services.booking_service import BookingService


class PaymentService:

    @staticmethod
    def process_payment(db: Session, booking_id, amount: float):
        # Mock payment: success if amount > 0
        status = PaymentStatus.success if amount > 0 else PaymentStatus.failed

        payment = Payment(
            booking_id=booking_id,
            amount=amount,
            status=status
        )
        payment = PaymentRepository.create_payment(db, payment)

        if status == PaymentStatus.success:
            BookingService.confirm_booking(db, booking_id)

        return payment