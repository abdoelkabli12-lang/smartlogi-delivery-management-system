from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from app.modules.delivery_history.models import DeliveryHistory
from app.modules.parcels.models import ParcelStatus


def get_delivery_history_by_id(
    db: Session, history_id: int
) -> DeliveryHistory | None:
    return db.scalar(
        select(DeliveryHistory).where(DeliveryHistory.id == history_id)
    )


def get_delivery_history_by_parcel_id(
    db: Session, parcel_id: int
) -> list[DeliveryHistory]:
    statement = (
        select(DeliveryHistory)
        .where(DeliveryHistory.parcel_id == parcel_id)
        .order_by(DeliveryHistory.changed_at, DeliveryHistory.id)
    )
    return list(db.scalars(statement).all())


def create_delivery_history(
    db: Session,
    parcel_id: int,
    status: ParcelStatus,
    comment: str | None = None,
) -> DeliveryHistory:
    history = DeliveryHistory(
        parcel_id=parcel_id,
        status=status,
        comment=comment,
    )
    db.add(history)
    db.flush()
    db.refresh(history)
    return history


def delete_delivery_history_for_parcel(db: Session, parcel_id: int) -> None:
    db.execute(
        delete(DeliveryHistory).where(DeliveryHistory.parcel_id == parcel_id)
    )