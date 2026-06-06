from datetime import datetime

from pydantic import BaseModel

class UserRegistration(BaseModel):
    first_name:str
    last_name:str
    email:str
    phone:str
    password:str


class UserLogin(BaseModel):
    email:str
    password:str


class LoginResponse(BaseModel):
    access_token:str
    token_type:str="bearer"


class UserProfileResponse(BaseModel):
    id:int
    first_name:str
    last_name:str
    email:str
    phone:str
    created_at:datetime
    updated_at:datetime