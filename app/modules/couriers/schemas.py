from pydantic import BaseModel, ConfigDict

class CourierCreate(BaseModel):
  first_name: str
  last_name: str
  phone: str
  vehicle: str
  zone_id: int

class CourierUpdate(BaseModel):
  first_name: str | None = None
  last_name: str | None = None
  phone: str | None = None
  vehicle: str | None = None
  zone_id: int | None = None

class CourierResponse(BaseModel):
  id: int
  user_id: int
  first_name: str
  last_name: str
  phone: str
  vehicle: str
  zone_id: int
  model_config = ConfigDict(from_attributes=True)