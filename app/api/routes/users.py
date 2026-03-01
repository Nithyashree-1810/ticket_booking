from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from uuid import UUID
from app.core.db import get_db
from app.core.dependencies import require_role
from app.schemas.user_schema import UserResponse
from app.services.user_service import UserService

router = APIRouter()

@router.get("/", response_model=list[UserResponse])
def list_users(
    db: Session = Depends(get_db),
    admin = Depends(require_role("admin"))
):
    return UserService.list_users(db)

@router.delete("/{user_id}")
def delete_user(
    user_id: UUID,
    db: Session = Depends(get_db),
    admin = Depends(require_role("admin"))
):
    UserService.delete_user(db, user_id)
    return {"message": "User deleted"}