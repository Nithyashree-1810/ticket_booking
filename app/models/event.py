from sqlalchemy import Column, String, Integer, ForeignKey, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid

from app.core.db import Base

class Event(Base):
    __tablename__ = "events"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String, nullable=False)
    description = Column(String)
    date = Column(DateTime, nullable=False)

    # Foreign Key to Venue
    venue_id = Column(UUID(as_uuid=True), ForeignKey("venues.id"), nullable=False)

    # Relationship back to Venue
    venue = relationship("Venue", back_populates="events")

    # Seats or bookings relationships (depends on your schema)
    seats = relationship("Seat", back_populates="event", cascade="all, delete-orphan")
    bookings = relationship("Booking", back_populates="event", cascade="all, delete-orphan")