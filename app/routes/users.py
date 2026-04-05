from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate
from app.utils.security import hash_password
from app.middleware.role import require_role
from app.utils.auth import get_current_user

router = APIRouter()

@router.post("/users")
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    if db.query(User).filter(User.email == user.email).first():
        raise HTTPException(status_code=400, detail="Email exists")

    u = User(
        name=user.name,
        email=user.email,
        password=hash_password(user.password),
        role=user.role,
        status="active"
    )

    db.add(u)
    db.commit()
    db.refresh(u)
    return u


@router.get("/users")
def get_users(db: Session = Depends(get_db), user=Depends(require_role(["admin"]))):
    return db.query(User).all()


@router.get("/me")
def current_user(db: Session = Depends(get_db), user=Depends(get_current_user)):
    return db.query(User).filter(User.id == user["user_id"]).first()


@router.put("/users/{user_id}")
def update_user(user_id: int, data: UserUpdate,
                db: Session = Depends(get_db),
                user=Depends(require_role(["admin"]))):
    u = db.query(User).filter(User.id == user_id).first()
    if not u:
        raise HTTPException(status_code=404, detail="Not found")

    for k, v in data.dict(exclude_unset=True).items():
        setattr(u, k, v)

    db.commit()
    db.refresh(u)
    return u


@router.delete("/users/{user_id}")
def delete_user(user_id: int,
                db: Session = Depends(get_db),
                user=Depends(require_role(["admin"]))):
    u = db.query(User).filter(User.id == user_id).first()
    if not u:
        raise HTTPException(status_code=404, detail="Not found")

    db.delete(u)
    db.commit()
    return {"message": "Deleted"}


@router.put("/users/{user_id}/role")
def change_role(user_id: int, role: str,
                db: Session = Depends(get_db),
                user=Depends(require_role(["admin"]))):
    if role not in ["admin", "analyst", "viewer"]:
        raise HTTPException(status_code=400, detail="Invalid role")

    u = db.query(User).filter(User.id == user_id).first()
    if not u:
        raise HTTPException(status_code=404, detail="Not found")

    u.role = role
    db.commit()
    return {"message": "Role updated"}


@router.get("/roles")
def roles():
    return ["admin", "analyst", "viewer"]