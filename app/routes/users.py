from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.schemas.user import UserCreate
from app.utils.security import hash_password

router = APIRouter()

@router.post("/users")
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    existing= db.query(User).filter(User.email==user.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="email already exists")
    
    db_user = User(
    name=user.name,
    email=user.email,
    password=hash_password(user.password),
    role=user.role,
    status="active"
)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user