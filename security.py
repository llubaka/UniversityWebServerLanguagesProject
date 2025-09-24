
import bcrypt
from jose import JWTError, jwt
from datetime import datetime, timedelta
from models.enums import UserRole

SECRET_KEY = "your_secret_key_here"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password.encode('utf-8'))

def create_access_token(data: dict, expires_delta: timedelta = None):
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def decode_access_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        return None

def create_user_token_data(user_id: int, username: str, role: str):
    return {
        "sub": str(user_id),
        "username": username,
        "role": role
    }

def check_admin_role(token_data: dict) -> bool:
    return token_data and token_data.get("role") == UserRole.ADMIN.value

def check_basic_role(token_data: dict) -> bool:
    return token_data and token_data.get("role") in [role.value for role in UserRole]
