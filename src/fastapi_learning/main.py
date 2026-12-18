from fastapi import FastAPI,Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from fastapi_learning.core.database import get_db,Base, engine
from fastapi_learning.users import models as user_models 
from fastapi_learning.users.router import router as users_router
from fastapi_learning.auth.router import router as auth_router




Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(users_router)
app.include_router(auth_router)


@app.get('/')
def root():
    return {'message': 'hello fast api!'}


@app.get('/test-db')
def db_test(db: Session = Depends(get_db)):
    version = db.execute(text("SELECT version()")).scalar()
    return {"db-version": version}