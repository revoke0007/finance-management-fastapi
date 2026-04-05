from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from app.database import get_db
from app.models.record import Record
from app.utils.auth import get_current_user

router = APIRouter(prefix="/dashboard")


@router.get("/summary")
def summary(db: Session = Depends(get_db), user=Depends(get_current_user)):
    income = db.query(func.sum(Record.amount)).filter(
        Record.type == "income",
        Record.is_deleted == False
    ).scalar() or 0

    expense = db.query(func.sum(Record.amount)).filter(
        Record.type == "expense",
        Record.is_deleted == False
    ).scalar() or 0

    return {"income": income, "expense": expense, "balance": income-expense}


@router.get("/recent")
def recent(db: Session = Depends(get_db), user=Depends(get_current_user)):
    return db.query(Record).filter(
        Record.is_deleted == False
    ).order_by(desc(Record.date)).limit(5).all()