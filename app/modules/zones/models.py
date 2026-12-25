from __future__ import annotations
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String
from app.core.database import Base
from typing import TYPE_CHECKING

if TYPE_CHECKING:
  from app.modules.couriers.models import Courier
  from app.modules.parcels.models import Parcel

class Zone(Base):
  __tablename__ = "zones"

  id: Mapped[int] = mapped_column(primary_key=True)
  name: Mapped[str] = mapped_column(String(100), nullable=False)
  postal_code: Mapped[str] = mapped_column(String(20), nullable=False)
  couriers: Mapped[list[Courier]] = relationship("Courier", back_populates="zone")
  parcels: Mapped[list[Parcel]] = relationship("Parcel", back_populates="zone")