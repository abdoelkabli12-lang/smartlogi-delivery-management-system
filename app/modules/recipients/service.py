from sqlalchemy.orm import Session

from app.modules.recipients import repository
from app.modules.recipients.models import Recipient
from app.modules.recipients.schemas import RecipientCreate, RecipientUpdate


def get_recipient(db: Session, recipient_id: int) -> Recipient:
    recipient = repository.get_recipient_by_id(db, recipient_id)
    if recipient is None:
        raise ValueError("Recipient not found")
    return recipient


def get_recipients(db: Session) -> list[Recipient]:
    return repository.get_all_recipients(db)


def create_recipient(
    db: Session, recipient_data: RecipientCreate, user_id: int | None = None
) -> Recipient:
    data = recipient_data.model_dump()
    data["user_id"] = user_id
    recipient = repository.create_recipient(db, data)
    db.commit()
    db.refresh(recipient)
    return recipient


def update_recipient(
    db: Session, recipient_id: int, recipient_data: RecipientUpdate
) -> Recipient:
    recipient = get_recipient(db, recipient_id)
    updated = repository.update_recipient(
        db, recipient, recipient_data.model_dump(exclude_unset=True)
    )
    db.commit()
    db.refresh(updated)
    return updated


def delete_recipient(db: Session, recipient_id: int) -> None:
    recipient = get_recipient(db, recipient_id)
    repository.delete_recipient(db, recipient)
    db.commit()