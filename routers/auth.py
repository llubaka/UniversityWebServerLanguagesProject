from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import engine
from models.dtos import UserCreate
from services.auth_service import register_user, login_user

from sqlalchemy.orm import sessionmaker

router = APIRouter()
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/register")
async def register(user: UserCreate, db: Session = Depends(get_db)):
    db_user = await register_user(db, user)
    return {"id": db_user.id, "username": db_user.username, "email": db_user.email}

@router.post("/login")
async def login(form_data: UserCreate, db: Session = Depends(get_db)):
    token = await login_user(db, form_data.username, form_data.password)
    if not token:
        raise HTTPException(status_code=400, detail="Invalid credentials")
    return {"access_token": token, "token_type": "bearer"}
