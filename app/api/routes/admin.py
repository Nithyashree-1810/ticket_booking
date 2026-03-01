from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.core.dependencies import require_role

router = APIRouter()

@router.get("/reports")
def reports(
    db: Session = Depends(get_db),
    admin = Depends(require_role("admin"))
):
    return {
        "total_events": db.execute("SELECT COUNT(*) FROM events").scalar(),
        "total_bookings": db.execute("SELECT COUNT(*) FROM bookings").scalar(),
        "total_revenue": db.execute("SELECT COALESCE(SUM(amount),0) FROM payments").scalar()
    }