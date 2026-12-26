from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.authorization import require_roles
from app.core.dependencies import get_db
from app.modules.authentication.models import User, UserRole
from app.modules.zones import service
from app.modules.zones.schemas import ZoneCreate, ZoneResponse, ZoneUpdate

zone_router = APIRouter(prefix="/zones", tags=["Zones"])


@zone_router.get("/", response_model=list[ZoneResponse])
def get_zones(
    db: Session = Depends(get_db),
    _current_user: User = Depends(
        require_roles(
            UserRole.LOGISTICS_MANAGER,
            UserRole.SENDER,
            UserRole.COURIER,
        )
    ),
) -> list[ZoneResponse]:
    return service.get_zones(db)


@zone_router.get("/{zone_id}", response_model=ZoneResponse)
def get_zone(
    zone_id: int,
    db: Session = Depends(get_db),
    _current_user: User = Depends(
        require_roles(
            UserRole.LOGISTICS_MANAGER,
            UserRole.SENDER,
            UserRole.COURIER,
        )
    ),
) -> ZoneResponse:
    try:
        return service.get_zone(db, zone_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Zone not found",
        )


@zone_router.post(
    "/", response_model=ZoneResponse, status_code=status.HTTP_201_CREATED
)
def create_zone(
    zone_data: ZoneCreate,
    db: Session = Depends(get_db),
    _current_user: User = Depends(require_roles(UserRole.LOGISTICS_MANAGER)),
) -> ZoneResponse:
    return service.create_zone(db, zone_data)


@zone_router.patch("/{zone_id}", response_model=ZoneResponse)
def update_zone(
    zone_id: int,
    zone_data: ZoneUpdate,
    db: Session = Depends(get_db),
    _current_user: User = Depends(require_roles(UserRole.LOGISTICS_MANAGER)),
) -> ZoneResponse:
    try:
        return service.update_zone(db, zone_id, zone_data)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Zone not found",
        )


@zone_router.delete(
    "/{zone_id}", status_code=status.HTTP_204_NO_CONTENT
)
def delete_zone(
    zone_id: int,
    db: Session = Depends(get_db),
    _current_user: User = Depends(require_roles(UserRole.LOGISTICS_MANAGER)),
) -> None:
    try:
        service.delete_zone(db, zone_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Zone not found",
        )