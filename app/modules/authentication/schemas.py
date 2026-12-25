from pydantic import BaseModel, ConfigDict, EmailStr

from app.modules.authentication.models import UserRole


class UserCreate(BaseModel):
  full_name: str
  email: EmailStr
  password: str

class UserLogin(BaseModel):
  email: EmailStr
  password: str

class UserResponse(BaseModel):
  id: int
  full_name: str
  email: EmailStr
  role: UserRole
  is_active:bool
  model_config = ConfigDict(from_attributes=True)


class LoginResponse(UserResponse):
  access_token: str
  token_type: str = "bearer"