from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.authorization import require_owner_or_manager, require_roles
from app.core.dependencies import get_db
from app.modules.authentication.models import User, UserRole
from app.modules.clients import service as client_service
from app.modules.parcels import service
from app.modules.parcels.models import Parcel, ParcelStatus
from app.modules.parcels.schemas import (
    ParcelCreate,
    ParcelResponse,
    ParcelUpdate,
)

parcel_router = APIRouter(prefix="/parcels", tags=["Parcels"])


def _require_parcel_access(current_user: User, parcel: Parcel) -> None:
    if current_user.role == UserRole.LOGISTICS_MANAGER:
        return
    if current_user.role == UserRole.SENDER:
        owner_user_id = parcel.client.user_id
    elif current_user.role == UserRole.COURIER:
        owner_user_id = (
            parcel.courier.user_id if parcel.courier is not None else None
        )
    else:
        owner_user_id = parcel.recipient.user_id
    require_owner_or_manager(current_user, owner_user_id)


@parcel_router.get("/", response_model=list[ParcelResponse])
def get_parcels(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(
            UserRole.LOGISTICS_MANAGER,
            UserRole.SENDER,
            UserRole.COURIER,
            UserRole.RECIPIENT,
        )
    ),
) -> list[ParcelResponse]:
    parcels = service.get_parcels(db)
    if current_user.role == UserRole.LOGISTICS_MANAGER:
        return parcels
    return [
        parcel
        for parcel in parcels
        if (
            (current_user.role == UserRole.SENDER
             and parcel.client.user_id == current_user.id)
            or (
                current_user.role == UserRole.COURIER
                and parcel.courier is not None
                and parcel.courier.user_id == current_user.id
            )
            or (
                current_user.role == UserRole.RECIPIENT
                and parcel.recipient.user_id == current_user.id
            )
        )
    ]


@parcel_router.get("/{parcel_id}", response_model=ParcelResponse)
def get_parcel(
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
) -> ParcelResponse:
    try:
        parcel = service.get_parcel(db, parcel_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Parcel not found",
        )
    _require_parcel_access(current_user, parcel)
    return parcel


@parcel_router.post(
    "/", response_model=ParcelResponse, status_code=status.HTTP_201_CREATED
)
def create_parcel(
    parcel_data: ParcelCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(UserRole.LOGISTICS_MANAGER, UserRole.SENDER)
    ),
) -> ParcelResponse:
    if current_user.role == UserRole.SENDER:
        try:
            client = client_service.get_client(db, parcel_data.client_id)
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Client not found",
            ) from None
        require_owner_or_manager(current_user, client.user_id)
        if (
            parcel_data.status != ParcelStatus.CREATED
            or parcel_data.courier_id is not None
        ):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Senders cannot assign couriers or set parcel status",
            )
    return service.create_parcel(db, parcel_data)


@parcel_router.patch("/{parcel_id}", response_model=ParcelResponse)
def update_parcel(
    parcel_id: int,
    parcel_data: ParcelUpdate,
    db: Session = Depends(get_db),
    _current_user: User = Depends(require_roles(UserRole.LOGISTICS_MANAGER)),
) -> ParcelResponse:
    try:
        return service.update_parcel(db, parcel_id, parcel_data)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Parcel not found",
        )


@parcel_router.delete(
    "/{parcel_id}", status_code=status.HTTP_204_NO_CONTENT
)
def delete_parcel(
    parcel_id: int,
    db: Session = Depends(get_db),
    _current_user: User = Depends(require_roles(UserRole.LOGISTICS_MANAGER)),
) -> None:
    try:
        service.delete_parcel(db, parcel_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Parcel not found",
        )