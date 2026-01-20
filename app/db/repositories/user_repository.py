from sqlalchemy.orm import Session
from app.db.models.user import User
from app.core.security import hash_password, verify_password
from app.core import constants

# Allowed roles in the system
ALLOWED_ROLES = [constants.ROLE_ADMIN, constants.ROLE_MANAGER, constants.ROLE_STAFF]


def create_user(
    db: Session,
    email: str,
    password: str,
    full_name: str | None = None,
    role: str = "staff",
) -> User:
    """
    Create a new user with hashed password and role.
    Default role is 'staff'.
    """
    if role not in ALLOWED_ROLES:
        raise ValueError(f"Role must be one of {ALLOWED_ROLES}")

    user = User(
        email=email,
        hashed_password=hash_password(password),
        full_name=full_name,
        role=role,
        is_active=True
    )

    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def get_user_by_email(db: Session, email: str) -> User | None:
    """
    Retrieve a user by email.
    """
    return db.query(User).filter(User.email == email).first()


def get_user_by_id(db: Session, user_id: int) -> User | None:
    """
    Retrieve a user by ID.
    """
    return db.query(User).filter(User.id == user_id).first()


def authenticate_user(db: Session, email: str, password: str) -> User | None:
    """
    Authenticate a user by email and password.
    Returns user if valid, else None.
    """
    user = get_user_by_email(db, email)
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user
