from sqlalchemy.orm import Session

from app.modules.couriers import repository
from app.modules.couriers.models import Courier
from app.modules.couriers.schemas import CourierCreate, CourierUpdate


def get_courier(db: Session, courier_id: int) -> Courier:
    courier = repository.get_courier_by_id(db, courier_id)
    if courier is None:
        raise ValueError("Courier not found")
    return courier


def get_couriers(db: Session) -> list[Courier]:
    return repository.get_all_couriers(db)


def create_courier(
    db: Session, courier_data: CourierCreate, user_id: int
) -> Courier:
    if repository.get_courier_by_user_id(db, user_id) is not None:
        raise ValueError("Courier profile already exists for this user")

    data = courier_data.model_dump()
    data["user_id"] = user_id
    courier = repository.create_courier(db, data)
    db.commit()
    db.refresh(courier)
    return courier


def update_courier(
    db: Session, courier_id: int, courier_data: CourierUpdate
) -> Courier:
    courier = get_courier(db, courier_id)
    updated = repository.update_courier(
        db, courier, courier_data.model_dump(exclude_unset=True)
    )
    db.commit()
    db.refresh(updated)
    return updated


def delete_courier(db: Session, courier_id: int) -> None:
    courier = get_courier(db, courier_id)
    repository.delete_courier(db, courier)
    db.commit()