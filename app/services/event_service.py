from sqlalchemy.orm import Session
from app.models.event import Event
from app.repositories.event_repo import EventRepository
from app.repositories.seat_repo import SeatRepository
from app.models.seat import Seat


class EventService:

    @staticmethod
    def create_event(db: Session, data, organizer_id):

        event = Event(
            title=data.title,
            venue=data.venue,
            date=data.date,
            total_seats=data.total_seats,
            organizer_id=organizer_id
        )

        event = EventRepository.create_event(db, event)

        # Auto-generate seats
        seats = []
        for i in range(1, data.total_seats + 1):
            seat_number = f"A{i}"
            seat = Seat(event_id=event.id, seat_number=seat_number)
            SeatRepository.create_seat(db, seat)
            seats.append(seat)

        return event

    @staticmethod
    def list_events(db: Session):
        return EventRepository.list_events(db)