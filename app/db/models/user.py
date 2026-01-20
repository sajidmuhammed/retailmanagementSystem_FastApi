from sqlalchemy import Column, Integer, String, Boolean
from app.db.base import Base
from app.core import constants

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    full_name = Column(String, nullable=True)

    # Roles: admin | manager | staff
    role = Column(String, index=True, default=constants.ROLE_STAFF, nullable=False)

    is_active = Column(Boolean, default=True)
