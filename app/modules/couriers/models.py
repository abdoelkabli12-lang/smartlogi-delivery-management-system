from __future__ import annotations
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey
from app.core.database import Base
from typing import TYPE_CHECKING

if TYPE_CHECKING:
  from app.modules.authentication.models import User
  from app.modules.zones.models import Zone
  from app.modules.parcels.models import Parcel
  
  
  
class Courier(Base) :
  __tablename__ = "couriers"
  
  id: Mapped[int] = mapped_column(primary_key=True)
  user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False, unique=True)
  first_name: Mapped[str] = mapped_column(String(100), nullable=False)
  last_name: Mapped[str] = mapped_column(String(100), nullable=False)
  phone: Mapped[str] = mapped_column(nullable=False)
  vehicle: Mapped[str] = mapped_column(String(50), nullable=False)
  zone_id: Mapped[int] = mapped_column(ForeignKey("zones.id", ondelete="RESTRICT"), nullable=False)
  user: Mapped[User] = relationship("User", back_populates="courier")
  zone: Mapped[Zone] = relationship("Zone", back_populates="couriers")
  parcels: Mapped[list[Parcel]] = relationship("Parcel", back_populates="courier")