from fastapi import HTTPException
from sqlalchemy.orm import Session
from datetime import timedelta, datetime

from app.core.security import (
    hash_password,
    verify_password,
    create_access_token as jwt_create_token
)
from app.repositories.user_repo import UserRepository
from app.models.user import User, UserRole


class AuthService:

    @staticmethod
    def register(db: Session, email: str, password: str, role: str):
        existing = UserRepository.get_user_by_email(db, email)
        if existing:
            raise HTTPException(400, "Email already registered")

        if role not in ["customer", "organizer", "admin"]:
            raise HTTPException(400, "Invalid role")

        user = User(
            email=email,
            password_hash=hash_password(password),
            role=UserRole(role)
        )

        return UserRepository.create_user(db, user)

    @staticmethod
    def authenticate(db: Session, email: str, password: str):
        user = UserRepository.get_user_by_email(db, email)
        if not user:
            return None

        if not verify_password(password, user.password_hash):
            return None

        return user

    @staticmethod
    def create_access_token(user):
        payload = {
            "sub": str(user.id),
            "role": user.role.value if hasattr(user.role, "value") else user.role,
            "exp": datetime.utcnow() + timedelta(hours=6)
        }

        token = jwt_create_token(payload)
        return token