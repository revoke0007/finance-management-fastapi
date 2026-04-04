# from fastapi import APIRouter, Depends
# from sqlalchemy.orm import Session
# from sqlalchemy import func
# from app.database import get_db
# from app.models.record import Record
# from app.utils.auth import get_current_user

# router = APIRouter(prefix="/dashboard")

# @router.get("/summary")
# def summary(db: Session = Depends(get_db), user=Depends(get_current_user)):
#     income = db.query(func.sum(Record.amount)).filter(Record.type == "income").scalar() or 0
#     expense = db.query(func.sum(Record.amount)).filter(Record.type == "expense").scalar() or 0

#     return {
#         "income": income,
#         "expense": expense,
#         "balance": income - expense
#     }



from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app.models.record import Record
from app.utils.auth import get_current_user

router = APIRouter(prefix="/dashboard")


@router.get("/category")
def category_summary(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    result = (
        db.query(Record.category, func.sum(Record.amount))
        .filter(Record.user_id == user["user_id"])
        .group_by(Record.category)
        .all()
    )
    return {category: total for category, total in result}


@router.get("/trends")
def monthly_trends(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    result = (
        db.query(
            func.strftime("%Y-%m", Record.date),
            func.sum(Record.amount)
        )
        .filter(Record.user_id == user["user_id"])
        .group_by(func.strftime("%Y-%m", Record.date))
        .all()
    )

    return [{"month": m, "total": t} for m, t in result]