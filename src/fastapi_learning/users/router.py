from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from fastapi_learning.core.database import get_db
from fastapi_learning.users import service
from fastapi_learning.users.schemas import CreateUser, UserRead

from fastapi_learning.auth.dependencies import get_current_user
from fastapi_learning.users.models import User


router = APIRouter(prefix='/users', tags=["Users"])

@router.post("", response_model=UserRead, status_code=201)
def register_user(data:CreateUser, db: Session = Depends(get_db) ):
    if service.get_user_by_email(db, data.email):
        raise HTTPException(status_code=409, details='Email Already Exist')
    return service.create_user(db, data)

@router.get("/me", response_model=UserRead)
def read_me(current_user: User = Depends(get_current_user)):
    return current_user