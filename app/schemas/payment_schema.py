from pydantic import BaseModel, Field
from uuid import UUID

class PaymentCreate(BaseModel):
    booking_id: UUID
    amount: float = Field(gt=0)

class PaymentResponse(BaseModel):
    id: UUID
    booking_id: UUID
    amount: float
    status: str

    class Config:
        orm_mode = True