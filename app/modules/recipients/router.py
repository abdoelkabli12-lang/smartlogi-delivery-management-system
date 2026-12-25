from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.modules.recipients import service
from app.modules.recipients.schemas import (
    RecipientCreate,
    RecipientResponse,
    RecipientUpdate,
)

recipient_router = APIRouter(prefix="/recipients", tags=["Recipients"])


@recipient_router.get("/", response_model=list[RecipientResponse])
def get_recipients(db: Session = Depends(get_db)) -> list[RecipientResponse]:
    return service.get_recipients(db)


@recipient_router.get("/{recipient_id}", response_model=RecipientResponse)
def get_recipient(
    recipient_id: int, db: Session = Depends(get_db)
) -> RecipientResponse:
    try:
        return service.get_recipient(db, recipient_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Recipient not found",
        )


@recipient_router.post(
    "/", response_model=RecipientResponse, status_code=status.HTTP_201_CREATED
)
def create_recipient(
    recipient_data: RecipientCreate,
    user_id: int | None = None,
    db: Session = Depends(get_db),
) -> RecipientResponse:
    return service.create_recipient(db, recipient_data, user_id)


@recipient_router.patch(
    "/{recipient_id}", response_model=RecipientResponse
)
def update_recipient(
    recipient_id: int,
    recipient_data: RecipientUpdate,
    db: Session = Depends(get_db),
) -> RecipientResponse:
    try:
        return service.update_recipient(db, recipient_id, recipient_data)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Recipient not found",
        )


@recipient_router.delete(
    "/{recipient_id}", status_code=status.HTTP_204_NO_CONTENT
)
def delete_recipient(
    recipient_id: int, db: Session = Depends(get_db)
) -> None:
    try:
        service.delete_recipient(db, recipient_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Recipient not found",
        )