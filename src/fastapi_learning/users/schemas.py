from pydantic import BaseModel, ConfigDict, EmailStr, Field


class CreateUser(BaseModel):
    email:EmailStr
    full_name:str
    password: str = Field(min_length=8, max_length=128)
    
    
class UserRead(BaseModel):
    id:int
    email:EmailStr
    full_name:str
    is_active:bool
    
    model_config = ConfigDict(from_attributes = True)
