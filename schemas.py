from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class UserBase(BaseModel):
    name: str
    email: str

class UserCreate(UserBase):
    pass

class User(UserBase):
    id: int
    is_active: bool
    qr_code_path: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True

class LunchRecordBase(BaseModel):
    user_id: int

class LunchRecordCreate(LunchRecordBase):
    pass

class LunchRecord(LunchRecordBase):
    id: int
    timestamp: datetime

    class Config:
        from_attributes = True 