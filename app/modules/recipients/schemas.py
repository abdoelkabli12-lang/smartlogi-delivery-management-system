from pydantic import BaseModel, EmailStr, ConfigDict

class RecipientCreate(BaseModel):
  first_name: str
  last_name: str
  email: EmailStr | None = None
  phone: str
  address: str

class RecipientUpdate(BaseModel):
  first_name: str | None = None
  last_name: str | None = None
  email: EmailStr | None = None
  phone: str | None = None
  address: str | None = None

class RecipientResponse(BaseModel):
  id: int
  user_id: int | None
  first_name: str
  last_name: str
  email: EmailStr | None = None
  phone: str
  address: str
  model_config = ConfigDict(from_attributes=True)