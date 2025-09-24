from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from security import decode_access_token, check_admin_role, check_basic_role

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

async def get_current_user_data(token: str = Depends(oauth2_scheme)):
    token_data = decode_access_token(token)
    if not token_data:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return token_data

async def require_admin(token_data: dict = Depends(get_current_user_data)):
    if not check_admin_role(token_data):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin privileges required"
        )
    return token_data

async def require_basic(token_data: dict = Depends(get_current_user_data)):
    if not check_basic_role(token_data):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Basic privileges required"
        )
    return token_data
