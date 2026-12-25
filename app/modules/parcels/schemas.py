from pydantic import BaseModel, ConfigDict, Field
from decimal import Decimal
from app.modules.parcels.models import ParcelStatus, ParcelPriority
from datetime import datetime

class ParcelCreate(BaseModel):
  description: str
  weight: Decimal
  status: ParcelStatus = ParcelStatus.CREATED
  priority: ParcelPriority = ParcelPriority.NORMAL
  destination_city: str
  courier_id: int | None = Field(default=None)
  client_id: int
  recipient_id: int
  zone_id: int

class ParcelUpdate(BaseModel):
  description: str | None = None
  weight: Decimal | None = None
  priority: ParcelPriority | None = None
  destination_city: str | None = None
  courier_id: int | None = Field(default=None)
  client_id: int | None = None
  recipient_id: int | None = None
  zone_id: int | None = None

class ParcelResponse(BaseModel):
  id: int
  description: str
  weight: Decimal
  status: ParcelStatus
  priority: ParcelPriority
  destination_city: str
  created_at: datetime
  courier_id: int | None = Field(default=None)
  client_id: int
  recipient_id: int
  zone_id: int
  model_config = ConfigDict(from_attributes=True)
  
class ParcelStatusUpdate(BaseModel):
  status: ParcelStatus
  comment: str | None = None
  proof_of_delivery: str | None = None