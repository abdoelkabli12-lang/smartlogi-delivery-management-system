from sqlalchemy.orm import Session

from app.modules.zones import repository
from app.modules.zones.models import Zone
from app.modules.zones.schemas import ZoneCreate, ZoneUpdate


def get_zone(db: Session, zone_id: int) -> Zone:
    zone = repository.get_zone_by_id(db, zone_id)
    if zone is None:
        raise ValueError("Zone not found")
    return zone


def get_zones(db: Session) -> list[Zone]:
    return repository.get_all_zones(db)


def create_zone(db: Session, zone_data: ZoneCreate) -> Zone:
    zone = repository.create_zone(db, zone_data.model_dump())
    db.commit()
    db.refresh(zone)
    return zone


def update_zone(
    db: Session, zone_id: int, zone_data: ZoneUpdate
) -> Zone:
    zone = get_zone(db, zone_id)
    updated = repository.update_zone(
        db, zone, zone_data.model_dump(exclude_unset=True)
    )
    db.commit()
    db.refresh(updated)
    return updated


def delete_zone(db: Session, zone_id: int) -> None:
    zone = get_zone(db, zone_id)
    repository.delete_zone(db, zone)
    db.commit()