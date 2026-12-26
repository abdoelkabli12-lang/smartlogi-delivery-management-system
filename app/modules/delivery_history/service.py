from sqlalchemy.orm import Session

from app.modules.delivery_history import repository
from app.modules.delivery_history.models import DeliveryHistory
from app.modules.parcels import repository as parcel_repository
from app.modules.parcels.models import ParcelStatus


def get_delivery_history(
    db: Session, parcel_id: int
) -> list[DeliveryHistory]:
    if parcel_repository.get_parcel_by_id(db, parcel_id) is None:
        raise ValueError("Parcel not found")
    return repository.get_delivery_history_by_parcel_id(db, parcel_id)


def record_delivery_history(
    db: Session,
    parcel_id: int,
    status: ParcelStatus,
    comment: str | None = None,
) -> DeliveryHistory:
    if parcel_repository.get_parcel_by_id(db, parcel_id) is None:
        raise ValueError("Parcel not found")
    history = repository.create_delivery_history(
        db, parcel_id, status, comment
    )
    parcel = parcel_repository.get_parcel_by_id(db, parcel_id)
    if parcel is None:
        raise ValueError("Parcel not found")
    parcel.status = status
    db.commit()
    db.refresh(history)
    return history