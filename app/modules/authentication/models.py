from __future__ import annotations
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from sqlalchemy import DateTime, func, String
from app.core.database import Base
from enum import Enum as PyEnum
from sqlalchemy import Enum as SQLAlchemyEnum
from typing import TYPE_CHECKING

if TYPE_CHECKING:
  from app.modules.clients.models import Client
  from app.modules.recipients.models import Recipient
  from app.modules.couriers.models import Courier
  

class UserRole(PyEnum) :
  LOGISTICS_MANAGER: str = "logistics_manager"
  COURIER: str = "courier"
  SENDER: str = "sender"
  RECIPIENT: str = "recipient"

class User(Base):
  __tablename__ = "users"
  id: Mapped[int] = mapped_column(primary_key=True)
  full_name: Mapped[str] = mapped_column(String(120), nullable=False)
  email: Mapped[str] = mapped_column(unique=True, index=True, nullable=False)
  hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
  role: Mapped[UserRole] = mapped_column(SQLAlchemyEnum(
                        UserRole,
                        values_callable=lambda enum: [member.value for member in enum]
                        ),
                        nullable=False)
  is_active: Mapped[bool] = mapped_column(nullable=False, default=True)
  created_at: Mapped[datetime] = mapped_column(
    DateTime(timezone=True),
    server_default=func.now(),
  )
  updated_at: Mapped[datetime] = mapped_column(
      DateTime(timezone=True),
      server_default=func.now(),
      onupdate=func.now()
  )
  client: Mapped[Client | None] = relationship("Client", back_populates="user")
  recipient: Mapped[Recipient | None] = relationship("Recipient", back_populates="user")
  courier: Mapped[Courier | None] = relationship("Courier", back_populates="user")