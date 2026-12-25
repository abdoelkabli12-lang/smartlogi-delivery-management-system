from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.modules.couriers import service
from app.modules.couriers.schemas import (
    CourierCreate,
    CourierResponse,
    CourierUpdate,
)

courier_router = APIRouter(prefix="/couriers", tags=["Couriers"])


@courier_router.get("/", response_model=list[CourierResponse])
def get_couriers(db: Session = Depends(get_db)) -> list[CourierResponse]:
    return service.get_couriers(db)


@courier_router.get("/{courier_id}", response_model=CourierResponse)
def get_courier(
    courier_id: int, db: Session = Depends(get_db)
) -> CourierResponse:
    try:
        return service.get_courier(db, courier_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Courier not found",
        )


@courier_router.post(
    "/", response_model=CourierResponse, status_code=status.HTTP_201_CREATED
)
def create_courier(
    courier_data: CourierCreate,
    user_id: int,
    db: Session = Depends(get_db),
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
) -> CourierResponse:
    try:
        return service.update_courier(db, courier_id, courier_data)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Courier not found",
        )


@courier_router.delete(
    "/{courier_id}", status_code=status.HTTP_204_NO_CONTENT
)
def delete_courier(courier_id: int, db: Session = Depends(get_db)) -> None:
    try:
        service.delete_courier(db, courier_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Courier not found",
        )