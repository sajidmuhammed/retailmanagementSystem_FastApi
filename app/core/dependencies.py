from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.db.repositories.user_repository import get_user_by_id
from app.core.jwt import decode_access_token
from app.core import constants

# OAuth2 scheme for JWT tokens
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


# ------------------------------
# Get current user from JWT
# ------------------------------
def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    """
    Decode JWT, fetch user from DB.
    Raises 401 if token is invalid or user not found.
    """
    payload = decode_access_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

    user_id = payload.get("user_id")
    if not user_id:
        raise HTTPException(status_code=401, detail="Invalid token payload")

    user = get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=401, detail="User not found")

    return user


# ------------------------------
# Role-based access
# ------------------------------
def admin_required(current_user = Depends(get_current_user)):
    """
    Only admin users can access
    """
    if current_user.role != constants.ROLE_ADMIN:
        raise HTTPException(status_code=403, detail="Admin access required")
    return current_user


def manager_required(current_user = Depends(get_current_user)):
    """
    Admin or Manager users can access
    """
    if current_user.role not in [constants.ROLE_ADMIN, constants.ROLE_MANAGER]:
        raise HTTPException(status_code=403, detail="Manager access required")
    return current_user


def staff_required(current_user = Depends(get_current_user)):
    """
    All users (admin/manager/staff) can access
    """
    if current_user.role not in [constants.ROLE_ADMIN, constants.ROLE_MANAGER, constants.ROLE_STAFF]:
        raise HTTPException(status_code=403, detail="Staff access required")
    return current_user
