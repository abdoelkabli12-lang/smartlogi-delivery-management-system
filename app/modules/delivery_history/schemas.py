from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.modules.parcels.models import ParcelStatus


class DeliveryHistoryCreate(BaseModel):
  status: ParcelStatus
  comment: str | None = None


class DeliveryHistoryResponse(BaseModel):
  id: int
  parcel_id: int
  status: ParcelStatus
  changed_at: datetime
  comment: str | None = None

  model_config = ConfigDict(from_attributes=True)