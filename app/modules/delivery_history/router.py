from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.authorization import require_owner_or_manager, require_roles
from app.core.dependencies import get_db
from app.modules.authentication.models import User, UserRole
from app.modules.delivery_history import service
from app.modules.delivery_history.schemas import (
    DeliveryHistoryCreate,
    DeliveryHistoryResponse,
)
from app.modules.parcels import service as parcel_service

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
    current_user: User = Depends(
        require_roles(
            UserRole.LOGISTICS_MANAGER,
            UserRole.SENDER,
            UserRole.COURIER,
            UserRole.RECIPIENT,
        )
    ),
) -> list[DeliveryHistoryResponse]:
    try:
        parcel = parcel_service.get_parcel(db, parcel_id)
        if current_user.role == UserRole.SENDER:
            owner_user_id = parcel.client.user_id
        elif current_user.role == UserRole.COURIER:
            owner_user_id = (
                parcel.courier.user_id if parcel.courier is not None else None
            )
        elif current_user.role == UserRole.RECIPIENT:
            owner_user_id = parcel.recipient.user_id
        else:
            owner_user_id = current_user.id
        require_owner_or_manager(current_user, owner_user_id)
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
    current_user: User = Depends(
        require_roles(UserRole.LOGISTICS_MANAGER, UserRole.COURIER)
    ),
) -> DeliveryHistoryResponse:
    try:
        parcel = parcel_service.get_parcel(db, parcel_id)
        if current_user.role == UserRole.COURIER:
            require_owner_or_manager(
                current_user,
                parcel.courier.user_id if parcel.courier is not None else None,
            )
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