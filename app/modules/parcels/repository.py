from typing import Any

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.parcels.models import Parcel


def get_parcel_by_id(db: Session, parcel_id: int) -> Parcel | None:
    return db.scalar(select(Parcel).where(Parcel.id == parcel_id))


def get_all_parcels(db: Session) -> list[Parcel]:
    return list(db.scalars(select(Parcel).order_by(Parcel.id)).all())


def create_parcel(db: Session, parcel_data: dict[str, Any]) -> Parcel:
    parcel = Parcel(**parcel_data)
    db.add(parcel)
    db.flush()
    db.refresh(parcel)
    return parcel


def update_parcel(
    db: Session, parcel: Parcel, parcel_data: dict[str, Any]
) -> Parcel:
    for field, value in parcel_data.items():
        setattr(parcel, field, value)
    db.flush()
    db.refresh(parcel)
    return parcel


def delete_parcel(db: Session, parcel: Parcel) -> None:
    db.delete(parcel)