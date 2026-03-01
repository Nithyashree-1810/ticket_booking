import uuid
import enum
from sqlalchemy import Column, Float, Enum, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.core.db import Base


class PaymentStatus(str, enum.Enum):
    success = "success"
    failed = "failed"


class Payment(Base):
    __tablename__ = "payments"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    booking_id = Column(
        UUID(as_uuid=True),
        ForeignKey("bookings.id", ondelete="CASCADE"),
        nullable=False
    )

    amount = Column(Float, nullable=False)
    status = Column(Enum(PaymentStatus), nullable=False)

    # Relationship pair with Booking.payments
    booking = relationship("Booking", back_populates="payments")