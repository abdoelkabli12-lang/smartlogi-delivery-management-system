from __future__ import annotations
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import DateTime, Enum as SQLAlchemyEnum, ForeignKey, Text, func
from app.core.database import Base
from datetime import datetime
from enum import Enum as PyEnum
from typing import TYPE_CHECKING
from app.modules.parcels.models import ParcelStatus


if TYPE_CHECKING:
  from app.modules.parcels.models import Parcel, ParcelStatus

class DeliveryHistory(Base):
  __tablename__ = "delivery_history"
  id: Mapped[int] = mapped_column(primary_key=True)
  parcel_id: Mapped[int] = mapped_column(ForeignKey("parcels.id", ondelete="CASCADE"), nullable=False)
  status: Mapped[ParcelStatus] = mapped_column(SQLAlchemyEnum(ParcelStatus, values_callable=lambda enum: [member.value for member in enum]), nullable=False)
  changed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
  comment: Mapped[str | None] = mapped_column(Text, nullable=True)
  parcel: Mapped[Parcel] = relationship("Parcel", back_populates="history")