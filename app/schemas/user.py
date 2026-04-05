from pydantic import BaseModel, EmailStr, validator
from typing import Optional


VALID_ROLES = ["admin", "analyst", "viewer"]
VALID_STATUS = ["active", "inactive"]


class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: str

    @validator("role")
    def validate_role(cls, v):
        if v not in VALID_ROLES:
            raise ValueError("Role must be admin, analyst, or viewer")
        return v


class UserUpdate(BaseModel):
    name: Optional[str] = None
    role: Optional[str] = None
    status: Optional[str] = None

    @validator("role")
    def validate_role(cls, v):
        if v and v not in VALID_ROLES:
            raise ValueError("Role must be admin, analyst, or viewer")
        return v

    @validator("status")
    def validate_status(cls, v):
        if v and v not in VALID_STATUS:
            raise ValueError("Status must be active or inactive")
        return v