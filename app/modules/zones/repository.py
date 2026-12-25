from typing import Any

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.zones.models import Zone


def get_zone_by_id(db: Session, zone_id: int) -> Zone | None:
    return db.scalar(select(Zone).where(Zone.id == zone_id))


def get_all_zones(db: Session) -> list[Zone]:
    return list(db.scalars(select(Zone).order_by(Zone.id)).all())


def create_zone(db: Session, zone_data: dict[str, Any]) -> Zone:
    zone = Zone(**zone_data)
    db.add(zone)
    db.flush()
    db.refresh(zone)
    return zone


def update_zone(db: Session, zone: Zone, zone_data: dict[str, Any]) -> Zone:
    for field, value in zone_data.items():
        setattr(zone, field, value)
    db.flush()
    db.refresh(zone)
    return zone


def delete_zone(db: Session, zone: Zone) -> None:
    db.delete(zone)