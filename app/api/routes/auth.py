from fastapi import APIRouter, Depends,HTTPException
from sqlalchemy.orm import Session
from app.schemas.auth_schema import RegisterSchema, LoginSchema, TokenResponse
from app.schemas.user_schema import UserResponse
from app.core.db import get_db
from app.services.auth_services import AuthService
from fastapi.security import OAuth2PasswordRequestForm


router = APIRouter()

@router.post("/register", response_model=UserResponse)
def register(data: RegisterSchema, db: Session = Depends(get_db)):
    user = AuthService.register(db, data.email, data.password, data.role)
    return user

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = AuthService.authenticate(db, email=form_data.username, password=form_data.password)
    if not user:
        raise HTTPException(status_code=400, detail="Invalid credentials")

    token = AuthService.create_access_token(user)
    return {"access_token": token, "token_type": "bearer"}