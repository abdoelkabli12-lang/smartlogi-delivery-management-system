from pydantic import BaseModel, EmailStr, ConfigDict

class ClientCreate(BaseModel):
  first_name: str
  last_name: str
  email: EmailStr
  phone: str
  address: str

class ClientUpdate(BaseModel):
  first_name: str | None = None
  last_name: str | None = None
  email: EmailStr | None = None
  phone: str | None = None
  address: str | None = None

class ClientResponse(BaseModel):
  id: int
  user_id: int
  first_name: str
  last_name: str
  email: EmailStr
  phone: str
  address: str
  model_config = ConfigDict(from_attributes=True)