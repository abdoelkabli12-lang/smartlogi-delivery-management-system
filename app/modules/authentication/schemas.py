from pydantic import BaseModel, EmailStr, ConfigDict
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