from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.record import Record
from app.schemas.record import RecordCreate
from app.middleware.role import require_role

router = APIRouter()

# @router.post("/records")
# def create_record(
#     record: RecordCreate,
#     db: Session = Depends(get_db),
#     user=Depends(require_role(["admin"]))
# ):
#     db_record = Record(**record.dict(), user_id=user["user_id"])
#     db.add(db_record)
#     db.commit()
#     db.refresh(db_record)
#     return db_record


# @router.get("/records")
# def get_records(
#     db: Session = Depends(get_db),
#     user=Depends(require_role(["admin", "analyst"]))
# ):
#     return db.query(Record).filter(Record.user_id == user["user_id"]).all()


@router.post("/records")
def create_record(
    record: RecordCreate,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin"]))
):
    db_record = Record(**record.dict(), user_id=user["user_id"])
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record


@router.get("/records")
def get_records(
    limit: int = 10,
    offset: int = 0,
    type: str = None,
    category: str = None,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "analyst"]))
):
    query = db.query(Record).filter(Record.user_id == user["user_id"])

    if type:
        query = query.filter(Record.type == type)

    if category:
        query = query.filter(Record.category == category)

    return query.offset(offset).limit(limit).all()