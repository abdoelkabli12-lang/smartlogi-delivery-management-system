from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from enum import Enum as PyEnum
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, Numeric, String, Text, func
from sqlalchemy import Enum as SQLAlchemyEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base

if TYPE_CHECKING:
  from app.modules.clients.models import Client
  from app.modules.couriers.models import Courier
  from app.modules.delivery_history.models import DeliveryHistory
  from app.modules.recipients.models import Recipient
  from app.modules.zones.models import Zone

class ParcelStatus(PyEnum):
  CREATED = "created"
  COLLECTED = "collected"
  IN_STOCK = "in_stock"
  IN_TRANSIT = "in_transit"
  DELIVERED = "delivered"

class ParcelPriority(PyEnum):
  LOW = "low"
  NORMAL = "normal"
  HIGH = "high"

class Parcel(Base):
  __tablename__ = "parcels"
  id: Mapped[int] = mapped_column(primary_key=True)
  description: Mapped[str] = mapped_column(Text, nullable=False)
  weight: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)
  status: Mapped[ParcelStatus] = mapped_column(SQLAlchemyEnum(ParcelStatus, values_callable=lambda enum: [member.value for member in enum]), nullable=False, default=ParcelStatus.CREATED)
  priority: Mapped[ParcelPriority] = mapped_column(SQLAlchemyEnum(ParcelPriority, values_callable=lambda enum: [member.value for member in enum]), nullable=False, default=ParcelPriority.NORMAL)
  destination_city: Mapped[str] = mapped_column(String(100), nullable=False)
  proof_of_delivery: Mapped[str | None] = mapped_column(String, nullable=True)
  courier_id: Mapped[int | None] = mapped_column(ForeignKey("couriers.id", ondelete="SET NULL"), nullable=True)
  client_id: Mapped[int] = mapped_column(ForeignKey("clients.id", ondelete="RESTRICT"), nullable=False)
  recipient_id: Mapped[int] = mapped_column(ForeignKey("recipients.id", ondelete="RESTRICT"), nullable=False)
  zone_id: Mapped[int] = mapped_column(ForeignKey("zones.id", ondelete="RESTRICT"), nullable=False)
  created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
  client: Mapped[Client] = relationship("Client", back_populates="parcels")
  recipient: Mapped[Recipient] = relationship("Recipient", back_populates="parcels")
  courier: Mapped[Courier | None] = relationship("Courier", back_populates="parcels")
  zone: Mapped[Zone] = relationship("Zone", back_populates="parcels")
  history: Mapped[list[DeliveryHistory]] = relationship("DeliveryHistory", back_populates="parcel")