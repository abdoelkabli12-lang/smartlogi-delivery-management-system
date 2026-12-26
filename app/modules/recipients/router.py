from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.authorization import require_owner_or_manager, require_roles
from app.core.dependencies import get_db
from app.modules.authentication.models import User, UserRole
from app.modules.recipients import service
from app.modules.recipients.schemas import (
    RecipientCreate,
    RecipientResponse,
    RecipientUpdate,
)

recipient_router = APIRouter(prefix="/recipients", tags=["Recipients"])


@recipient_router.get("/", response_model=list[RecipientResponse])
def get_recipients(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(UserRole.LOGISTICS_MANAGER, UserRole.RECIPIENT)
    ),
) -> list[RecipientResponse]:
    recipients = service.get_recipients(db)
    if current_user.role == UserRole.RECIPIENT:
        return [
            recipient
            for recipient in recipients
            if recipient.user_id == current_user.id
        ]
    return recipients


@recipient_router.get("/{recipient_id}", response_model=RecipientResponse)
def get_recipient(
    recipient_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(UserRole.LOGISTICS_MANAGER, UserRole.RECIPIENT)
    ),
) -> RecipientResponse:
    try:
        recipient = service.get_recipient(db, recipient_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Recipient not found",
        )
    require_owner_or_manager(current_user, recipient.user_id)
    return recipient


@recipient_router.post(
    "/", response_model=RecipientResponse, status_code=status.HTTP_201_CREATED
)
def create_recipient(
    recipient_data: RecipientCreate,
    user_id: int | None = None,
    db: Session = Depends(get_db),
    _current_user: User = Depends(require_roles(UserRole.LOGISTICS_MANAGER)),
) -> RecipientResponse:
    return service.create_recipient(db, recipient_data, user_id)


@recipient_router.patch(
    "/{recipient_id}", response_model=RecipientResponse
)
def update_recipient(
    recipient_id: int,
    recipient_data: RecipientUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(UserRole.LOGISTICS_MANAGER, UserRole.RECIPIENT)
    ),
) -> RecipientResponse:
    try:
        recipient = service.get_recipient(db, recipient_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Recipient not found",
        )
    require_owner_or_manager(current_user, recipient.user_id)
    return service.update_recipient(db, recipient_id, recipient_data)


@recipient_router.delete(
    "/{recipient_id}", status_code=status.HTTP_204_NO_CONTENT
)
def delete_recipient(
    recipient_id: int,
    db: Session = Depends(get_db),
    _current_user: User = Depends(require_roles(UserRole.LOGISTICS_MANAGER)),
) -> None:
    try:
        service.delete_recipient(db, recipient_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Recipient not found",
        )