from typing import Any

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.clients.models import Client


def get_client_by_id(db: Session, client_id: int) -> Client | None:
    return db.scalar(select(Client).where(Client.id == client_id))


def get_client_by_user_id(db: Session, user_id: int) -> Client | None:
    return db.scalar(select(Client).where(Client.user_id == user_id))


def get_all_clients(db: Session) -> list[Client]:
    return list(db.scalars(select(Client).order_by(Client.id)).all())


def create_client(db: Session, client_data: dict[str, Any]) -> Client:
    client = Client(**client_data)
    db.add(client)
    db.flush()
    db.refresh(client)
    return client


def update_client(
    db: Session, client: Client, client_data: dict[str, Any]
) -> Client:
    for field, value in client_data.items():
        setattr(client, field, value)
    db.flush()
    db.refresh(client)
    return client


def delete_client(db: Session, client: Client) -> None:
    db.delete(client)