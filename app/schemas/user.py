from pydantic import BaseModel, ConfigDict, EmailStr, Field

class UserLogin(BaseModel):
    email: str = Field(...,min_length=5, max_length=50 ,alias="email")
    password: str = Field(..., alias="password")

class UserResponse(BaseModel):
    pass