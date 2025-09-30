from models.db_models import User
from models.dtos import UserRead, UserCreate
from sqlalchemy.orm import Session
from security import hash_password
from models.mapper import user_dto_from_model, user_model_from_create

def get_user(db: Session, user_id: int) -> UserRead:
    db_user = db.query(User).filter(User.id == user_id).first()
    return user_dto_from_model(db_user) if db_user else None

def get_user_by_username(db: Session, username: str) -> UserRead:
    db_user = db.query(User).filter(User.username == username).first()
    return user_dto_from_model(db_user) if db_user else None

def get_users(db: Session, skip: int = 0, limit: int = 100) -> list[UserRead]:
    db_users = db.query(User).offset(skip).limit(limit).all()
    return [user_dto_from_model(user) for user in db_users]

def create_user(db: Session, user: UserCreate) -> UserRead:
    db_user = user_model_from_create(user)
    db_user.hashed_password = hash_password(user.password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return user_dto_from_model(db_user)

def update_user(db: Session, user_id: int, user: UserCreate) -> UserRead:
    db_user = db.query(User).filter(User.id == user_id).first()
    if db_user:
        db_user.username = user.username
        db_user.email = user.email
        db_user.hashed_password = hash_password(user.password)
        db.commit()
        db.refresh(db_user)
        return user_dto_from_model(db_user)
    return None

def delete_user(db: Session, user_id: int) -> UserRead:
    db_user = db.query(User).filter(User.id == user_id).first()
    if db_user:
        db.delete(db_user)
        db.commit()
        return user_dto_from_model(db_user)
    return None

def toggle_user_active_status(db: Session, user_id: int, is_active: bool):
    db_user = get_user(db, user_id)
    if db_user:
        db_user.is_active = 1 if is_active else 0
        db.commit()
        db.refresh(db_user)
    return db_user

def get_user_by_username_with_password(db: Session, username: str) -> User:
    return db.query(User).filter(User.username == username).first()
