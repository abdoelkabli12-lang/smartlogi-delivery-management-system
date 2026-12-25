from pydantic import BaseModel, ConfigDict, Field

class ZoneCreate(BaseModel):
  name: str
  postal_code: str

class ZoneUpdate(BaseModel):
  name: str | None = Field(default=None)
  postal_code: str | None = Field(default=None)

class ZoneResponse(BaseModel):
  id: int
  name: str
  postal_code: str
  model_config = ConfigDict(from_attributes=True)