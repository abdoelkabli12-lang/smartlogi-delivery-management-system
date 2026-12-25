from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.modules.parcels import service
from app.modules.parcels.schemas import (
    ParcelCreate,
    ParcelResponse,
    ParcelUpdate,
)

parcel_router = APIRouter(prefix="/parcels", tags=["Parcels"])


@parcel_router.get("/", response_model=list[ParcelResponse])
def get_parcels(db: Session = Depends(get_db)) -> list[ParcelResponse]:
    return service.get_parcels(db)


@parcel_router.get("/{parcel_id}", response_model=ParcelResponse)
def get_parcel(
    parcel_id: int, db: Session = Depends(get_db)
) -> ParcelResponse:
    try:
        return service.get_parcel(db, parcel_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Parcel not found",
        )


@parcel_router.post(
    "/", response_model=ParcelResponse, status_code=status.HTTP_201_CREATED
)
def create_parcel(
    parcel_data: ParcelCreate,
    db: Session = Depends(get_db),
) -> ParcelResponse:
    return service.create_parcel(db, parcel_data)


@parcel_router.patch("/{parcel_id}", response_model=ParcelResponse)
def update_parcel(
    parcel_id: int,
    parcel_data: ParcelUpdate,
    db: Session = Depends(get_db),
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
def delete_parcel(parcel_id: int, db: Session = Depends(get_db)) -> None:
    try:
        service.delete_parcel(db, parcel_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Parcel not found",
        )