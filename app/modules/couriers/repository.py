from typing import Any

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.couriers.models import Courier


def get_courier_by_id(db: Session, courier_id: int) -> Courier | None:
    return db.scalar(select(Courier).where(Courier.id == courier_id))


def get_courier_by_user_id(db: Session, user_id: int) -> Courier | None:
    return db.scalar(select(Courier).where(Courier.user_id == user_id))


def get_all_couriers(db: Session) -> list[Courier]:
    return list(db.scalars(select(Courier).order_by(Courier.id)).all())


def create_courier(db: Session, courier_data: dict[str, Any]) -> Courier:
    courier = Courier(**courier_data)
    db.add(courier)
    db.flush()
    db.refresh(courier)
    return courier


def update_courier(
    db: Session, courier: Courier, courier_data: dict[str, Any]
) -> Courier:
    for field, value in courier_data.items():
        setattr(courier, field, value)
    db.flush()
    db.refresh(courier)
    return courier


def delete_courier(db: Session, courier: Courier) -> None:
    db.delete(courier)