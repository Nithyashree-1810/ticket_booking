from sqlalchemy.orm import Session
from app.models.venue import Venue
from app.repositories.venue_repo import VenueRepository

class VenueService:

    @staticmethod
    def create_venue(db: Session, data):
        venue = Venue(**data)
        return VenueRepository.create_venue(db, venue)

    @staticmethod
    def list_venues(db: Session):
        return VenueRepository.get_all_venues(db)

    @staticmethod
    def update_venue(db: Session, venue_id: str, data):
        return VenueRepository.update_venue(db, venue_id, data)

    @staticmethod
    def delete_venue(db: Session, venue_id: str):
        return VenueRepository.delete_venue(db, venue_id)