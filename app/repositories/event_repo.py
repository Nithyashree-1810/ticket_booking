from sqlalchemy.orm import Session
from app.models.event import Event

class EventRepository:

    @staticmethod
    def create_event(db: Session, event: Event):
        db.add(event)
        db.commit()
        db.refresh(event)
        return event

    @staticmethod
    def get_event(db: Session, event_id):
        return db.query(Event).filter(Event.id == event_id).first()

    @staticmethod
    def list_events(db: Session):
        return db.query(Event).order_by(Event.date.asc()).all()