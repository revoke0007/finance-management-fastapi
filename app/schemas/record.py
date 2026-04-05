from pydantic import BaseModel, Field, validator
from datetime import date
from typing import Optional

class RecordCreate(BaseModel):
    amount: float = Field(gt=0)
    type: str
    category: str
    date: date
    notes: Optional[str] = None

    @validator("type")
    def validate_type(cls, v):
        if v not in ["income", "expense"]:
            raise ValueError("Type must be 'income' or 'expense'")
        return v