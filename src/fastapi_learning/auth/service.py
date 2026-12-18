from sqlalchemy.orm import Session

from fastapi_learning.core.security import verify_password
from fastapi_learning.users.models import User
from fastapi_learning.users.service import get_user_by_email


def authenticate_user(db: Session, email: str, password: str) -> User | None:
    user = get_user_by_email(db, email)
    if user is None or not verify_password(password, user.hashed_password): 
        return None
    return user