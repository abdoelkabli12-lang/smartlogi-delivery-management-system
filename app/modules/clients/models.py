from __future__ import annotations
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey, Text
from app.core.database import Base
from typing import TYPE_CHECKING

if TYPE_CHECKING:
  from app.modules.authentication.models import User
  from app.modules.parcels.models import Parcel

class Client(Base):
  __tablename__ = "clients"
  
  id: Mapped[int] = mapped_column(primary_key=True)
  user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False, unique=True)
  first_name: Mapped[str] = mapped_column(String(100), nullable=False)
  last_name: Mapped[str] = mapped_column(String(100), nullable=False)
  email: Mapped[str] = mapped_column(String(150), nullable=False)
  phone: Mapped[str] = mapped_column(nullable=False)
  address: Mapped[str] = mapped_column(Text, nullable=False)
  user: Mapped[User] = relationship("User", back_populates="client")
  parcels: Mapped[list[Parcel]] = relationship("Parcel",back_populates="client")