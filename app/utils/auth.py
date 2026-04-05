from jose import jwt
from datetime import datetime, timedelta
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer
from app.database import SessionLocal
from app.models.user import User

SECRET_KEY = "secret123"
ALGORITHM = "HS256"

security = HTTPBearer()

def create_access_token(data: dict):
    data.update({"exp": datetime.utcnow() + timedelta(hours=2)})
    return jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)

def get_current_user(token=Depends(security)):
    try:
        payload = jwt.decode(token.credentials, SECRET_KEY, algorithms=[ALGORITHM])

        db = SessionLocal()
        user = db.query(User).filter(User.id == payload["user_id"]).first()

        if not user or user.status != "active":
            raise HTTPException(status_code=403, detail="Inactive user")

        return {"user_id": user.id, "role": user.role}

    except:
        raise HTTPException(status_code=401, detail="Invalid token")