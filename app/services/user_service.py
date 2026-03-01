from sqlalchemy.orm import Session
from app.repositories.user_repo import UserRepository


class UserService:

    @staticmethod
    def list_users(db: Session):
        return UserRepository.get_all_users(db)

    @staticmethod
    def delete_user(db: Session, user_id):
        user = UserRepository.get_user_by_id(db, user_id)
        if not user:
            raise Exception("User not found")

        UserRepository.delete_user(db, user)
        return True