from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.record import Record
from app.schemas.record import RecordCreate
from app.middleware.role import require_role
from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)

router = APIRouter(prefix="/records")


# ✅ CREATE
@router.post("/")
@limiter.limit("10/minute")
def create_record(
    request: Request,
    record: RecordCreate,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin"]))
):
    r = Record(**record.dict(), user_id=user["user_id"])
    db.add(r)
    db.commit()
    db.refresh(r)
    return r


# ✅ READ
@router.get("/")
def get_records(
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "analyst"])),
    limit: int = 10,
    offset: int = 0
):
    return db.query(Record).filter(
        Record.user_id == user["user_id"],
        Record.is_deleted == False
    ).offset(offset).limit(limit).all()


# ✅ UPDATE
@router.put("/{id}")
def update_record(
    id: int,
    data: RecordCreate,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin"]))
):
    r = db.query(Record).filter(Record.id == id).first()

    if not r:
        raise HTTPException(status_code=404, detail="Record not found")

    if r.is_deleted:
        raise HTTPException(status_code=400, detail="Cannot update deleted record")

    for k, v in data.dict().items():
        setattr(r, k, v)

    db.commit()
    db.refresh(r)
    return r


# ✅ DELETE (SOFT DELETE)
@router.delete("/{id}")
def delete_record(
    id: int,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin"]))
):
    r = db.query(Record).filter(Record.id == id).first()

    if not r:
        raise HTTPException(status_code=404, detail="Record not found")

    if r.is_deleted:
        raise HTTPException(status_code=400, detail="Record already deleted")

    r.is_deleted = True
    db.commit()

    return {"message": "Record soft deleted"}