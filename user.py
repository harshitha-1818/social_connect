from pydantic import BaseModel, EmailStr
from datetime import datetime


# -------------------------
# Request schema (input)
# -------------------------
class UserCreate(BaseModel):
    email: EmailStr
    password: str


# -------------------------
# Response schema (output)
# -------------------------
class UserOut(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime

    class Config:
        orm_mode = True
