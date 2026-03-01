from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.payment_schema import PaymentCreate, PaymentResponse
from app.services.payment_service import PaymentService
from app.core.db import get_db

router = APIRouter()

@router.post("/", response_model=PaymentResponse)
def process_payment(
    data: PaymentCreate,
    db: Session = Depends(get_db)
):
    return PaymentService.process_payment(db, data.booking_id, data.amount)