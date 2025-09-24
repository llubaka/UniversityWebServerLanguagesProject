from models.db_models import User
from models.dtos import UserCreate, UserRead
from security import hash_password, verify_password, create_access_token
from sqlalchemy.orm import Session

async def register_user(db: Session, user_create: UserCreate):
    hashed_pw = hash_password(user_create.password)
    user = User(
        username=user_create.username,
        email=user_create.email,
        hashed_password=hashed_pw,
        role=user_create.role
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

async def login_user(db: Session, username: str, password: str):
    user = db.query(User).filter(User.username == username).first()
    if user and verify_password(password, user.hashed_password):
        token_data = {
            "sub": str(user.id),
            "username": user.username,
            "role": user.role
        }
        token = create_access_token(token_data)
        return token
    return None
