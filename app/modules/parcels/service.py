from sqlalchemy.orm import Session

from app.modules.delivery_history import repository as history_repository
from app.modules.parcels import repository
from app.modules.parcels.models import Parcel
from app.modules.parcels.schemas import ParcelCreate, ParcelUpdate
from app.modules.couriers import repository as courier_repository


def get_parcel(db: Session, parcel_id: int) -> Parcel:
    parcel = repository.get_parcel_by_id(db, parcel_id)
    if parcel is None:
        raise ValueError("Parcel not found")
    return parcel


def get_parcels(db: Session) -> list[Parcel]:
    return repository.get_all_parcels(db)


def create_parcel(db: Session, parcel_data: ParcelCreate) -> Parcel:
    try:
        if parcel_data.courier_id is not None:
            courier = courier_repository.get_courier_by_id(db, parcel_data.courier_id)
            if courier is None or courier.zone_id != parcel_data.zone_id:
                raise ValueError ("an error occured in the courier")
        parcel = repository.create_parcel(db, parcel_data.model_dump())
        history_repository.create_delivery_history(
            db, parcel.id, parcel.status, comment="Parcel created"
        )
        db.commit()
        db.refresh(parcel)
        return parcel
    except Exception:
        db.rollback()
        raise


def update_parcel(
    db: Session, parcel_id: int, parcel_data: ParcelUpdate
) -> Parcel:
    try:
        parcel = get_parcel(db, parcel_id)
        if "courier_id" in parcel_data.model_fields_set:
            effective_courier_id = parcel_data.courier_id
        else:
            effective_courier_id = parcel.courier_id
        if "zone_id" in parcel_data.model_fields_set:
            effective_zone_id = parcel_data.zone_id
        else:
            effective_zone_id = parcel.zone_id
        if effective_courier_id is not None:
            courier = courier_repository.get_courier_by_id(
                db, effective_courier_id
            )
            if courier is None or courier.zone_id != effective_zone_id:
                raise ValueError("Courier does not belong to the parcel's zone")
        previous_status = parcel.status
        updated = repository.update_parcel(
            db, parcel, parcel_data.model_dump(exclude_unset=True)
        )
        if updated.status != previous_status:
            history_repository.create_delivery_history(
                db, updated.id, updated.status
            )
        db.commit()
        db.refresh(updated)
        return updated

    except Exception:
        db.rollback()
        raise

def delete_parcel(db: Session, parcel_id: int) -> None:
    parcel = get_parcel(db, parcel_id)
    history_repository.delete_delivery_history_for_parcel(db, parcel.id)
    repository.delete_parcel(db, parcel)
    db.commit()
    
