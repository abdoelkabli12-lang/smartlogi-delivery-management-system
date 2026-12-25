from typing import Any

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.recipients.models import Recipient


def get_recipient_by_id(db: Session, recipient_id: int) -> Recipient | None:
    return db.scalar(select(Recipient).where(Recipient.id == recipient_id))


def get_all_recipients(db: Session) -> list[Recipient]:
    return list(db.scalars(select(Recipient).order_by(Recipient.id)).all())


def create_recipient(db: Session, recipient_data: dict[str, Any]) -> Recipient:
    recipient = Recipient(**recipient_data)
    db.add(recipient)
    db.flush()
    db.refresh(recipient)
    return recipient


def update_recipient(
    db: Session, recipient: Recipient, recipient_data: dict[str, Any]
) -> Recipient:
    for field, value in recipient_data.items():
        setattr(recipient, field, value)
    db.flush()
    db.refresh(recipient)
    return recipient


def delete_recipient(db: Session, recipient: Recipient) -> None:
    db.delete(recipient)