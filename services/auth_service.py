from models.db_models import User
from models.dtos import UserCreate, UserRead
from security import hash_password, verify_password, create_access_token
from sqlalchemy.orm import Session

# Authentication service: registration, login

# Примерна функция за регистрация
async def register_user(db: Session, user_create: UserCreate):
    hashed_pw = hash_password(user_create.password)
    user = User(username=user_create.username, email=user_create.email, hashed_password=hashed_pw)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

# Примерна функция за логин
async def login_user(db: Session, username: str, password: str):
    user = db.query(User).filter(User.username == username).first()
    if user and verify_password(password, user.hashed_password):
        token = create_access_token({"sub": user.username})
        return token
    return None
