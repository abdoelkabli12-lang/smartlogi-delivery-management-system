from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.authorization import require_owner_or_manager, require_roles
from app.core.dependencies import get_db
from app.modules.authentication.models import User, UserRole
from app.modules.couriers import service
from app.modules.couriers.schemas import (
    CourierCreate,
    CourierResponse,
    CourierUpdate,
)

courier_router = APIRouter(prefix="/couriers", tags=["Couriers"])


@courier_router.get("/", response_model=list[CourierResponse])
def get_couriers(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(UserRole.LOGISTICS_MANAGER, UserRole.COURIER)
    ),
) -> list[CourierResponse]:
    couriers = service.get_couriers(db)
    if current_user.role == UserRole.COURIER:
        return [courier for courier in couriers if courier.user_id == current_user.id]
    return couriers


@courier_router.get("/{courier_id}", response_model=CourierResponse)
def get_courier(
    courier_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(UserRole.LOGISTICS_MANAGER, UserRole.COURIER)
    ),
) -> CourierResponse:
    try:
        courier = service.get_courier(db, courier_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Courier not found",
        )
    require_owner_or_manager(current_user, courier.user_id)
    return courier


@courier_router.post(
    "/", response_model=CourierResponse, status_code=status.HTTP_201_CREATED
)
def create_courier(
    courier_data: CourierCreate,
    user_id: int,
    db: Session = Depends(get_db),
    _current_user: User = Depends(require_roles(UserRole.LOGISTICS_MANAGER)),
) -> CourierResponse:
    try:
        return service.create_courier(db, courier_data, user_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Courier profile already exists for this user",
        )


@courier_router.patch("/{courier_id}", response_model=CourierResponse)
def update_courier(
    courier_id: int,
    courier_data: CourierUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(UserRole.LOGISTICS_MANAGER, UserRole.COURIER)
    ),
) -> CourierResponse:
    try:
        courier = service.get_courier(db, courier_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Courier not found",
        )
    require_owner_or_manager(current_user, courier.user_id)
    return service.update_courier(db, courier_id, courier_data)


@courier_router.delete(
    "/{courier_id}", status_code=status.HTTP_204_NO_CONTENT
)
def delete_courier(
    courier_id: int,
    db: Session = Depends(get_db),
    _current_user: User = Depends(require_roles(UserRole.LOGISTICS_MANAGER)),
) -> None:
    try:
        service.delete_courier(db, courier_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Courier not found",
        )