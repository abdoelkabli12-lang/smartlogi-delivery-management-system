from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.modules.delivery_history import service
from app.modules.delivery_history.schemas import (
    DeliveryHistoryCreate,
    DeliveryHistoryResponse,
)

delivery_history_router = APIRouter(
    prefix="/parcels/{parcel_id}/history",
    tags=["Delivery history"],
)


@delivery_history_router.get(
    "", response_model=list[DeliveryHistoryResponse]
)
def get_delivery_history(
    parcel_id: int,
    db: Session = Depends(get_db),
) -> list[DeliveryHistoryResponse]:
    try:
        return service.get_delivery_history(db, parcel_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Parcel not found",
        )


@delivery_history_router.post(
    "",
    response_model=DeliveryHistoryResponse,
    status_code=status.HTTP_201_CREATED,
)
def record_delivery_history(
    parcel_id: int,
    history_data: DeliveryHistoryCreate,
    db: Session = Depends(get_db),
) -> DeliveryHistoryResponse:
    try:
        return service.record_delivery_history(
            db,
            parcel_id,
            history_data.status,
            history_data.comment,
        )
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Parcel not found",
        )