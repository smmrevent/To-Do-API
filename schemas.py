from pydantic import BaseModel, EmailStr
from typing import Optional

class TaskCreate(BaseModel):
    name: str

class UserCreate(BaseModel):
    email: EmailStr
    name: str
    password: str

class TaskUpdate(BaseModel):
    name: Optional[str] = None
    status: Optional[bool] = None

class UserLogin(BaseModel):
    email: EmailStr
    password: str