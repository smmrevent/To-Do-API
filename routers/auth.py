
from fastapi import APIRouter

from fastapi import HTTPException

from fastapi.params import Depends

from database import engine, SessionLocal

from models import User
from schemas import UserCreate, UserLogin
from sqlalchemy.orm import Session
from security import pwd_context
from config import settings
from datetime import timedelta, datetime, UTC
import jwt
from fastapi import Response, Request

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_current_user(request: Request, db: Session = Depends(get_db)):
    token = request.cookies.get("access_token")
    if not token:
        raise HTTPException(status_code=401, detail="Unauthorized")
    payload = jwt.decode(
        token,
        settings.SECRET_KEY,
        algorithms=["HS256"]
    )
    user = db.query(User).filter(User.id == payload["user_id"]).first()
    if not user:
        raise HTTPException(status_code=404, detail="Incorrect credentials")
    return user


@router.post("/register")
def reg_user(user: UserCreate, db: Session = Depends(get_db)):
    hashed_password = pwd_context.hash(user.password)
    new_user = User(username = user.name,email = user.email, password_hash = hashed_password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"message": "user registered"}

@router.post("/login")
def login_user(data: UserLogin, response: Response, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == data.email).first()
    if user is None:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    verify = pwd_context.verify(data.password, user.password_hash)
    if not verify:
        raise HTTPException(status_code=401, detail="Invalid password")
    expire = datetime.now(UTC) + timedelta(minutes=30)
    payload = {
        "user_id": user.id,
        "username": user.username,
        "exp": expire.timestamp()
    }
    access_token = jwt.encode(
        payload,
        settings.SECRET_KEY,
        algorithm="HS256"
    )
    response.set_cookie(
        key="access_token",
        value=access_token,
        httponly=True
    )
    return {"access_token": access_token}
