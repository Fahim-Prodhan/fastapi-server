from sqlalchemy import select
from sqlalchemy.orm import Session

from fastapi_learning.core.security import hash_password
from fastapi_learning.users.models import User
from fastapi_learning.users.schemas import CreateUser


def get_user_by_email(db: Session, email:str) -> User | None:
    query = select(User).where(User.email == email.lower())
    return db.scalars(query).first()

def create_user(db: Session, data:CreateUser) -> User:
    user = User(
        email=data.email.lower(),
        full_name=data.full_name,
        hashed_password=hash_password(data.password)
    )
    
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def get_user_by_id(db: Session, user_id: int) -> User | None:
    return db.get(User, user_id)
