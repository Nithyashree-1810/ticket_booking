from sqlalchemy.orm import Session
from app.models.venue import Venue

class VenueRepository:

    @staticmethod
    def create_venue(db: Session, venue: Venue):
        db.add(venue)
        db.commit()
        db.refresh(venue)
        return venue

    @staticmethod
    def get_all_venues(db: Session):
        return db.query(Venue).all()

    @staticmethod
    def get_venue(db: Session, venue_id: str):
        return db.query(Venue).filter(Venue.id == venue_id).first()

    @staticmethod
    def update_venue(db: Session, venue_id: str, data: dict):
        venue = db.query(Venue).filter(Venue.id == venue_id).first()
        if not venue:
            return None
        for key, value in data.items():
            setattr(venue, key, value)
        db.commit()
        db.refresh(venue)
        return venue

    @staticmethod
    def delete_venue(db: Session, venue_id: str):
        venue = db.query(Venue).filter(Venue.id == venue_id).first()
        if not venue:
            return None
        db.delete(venue)
        db.commit()
        return True