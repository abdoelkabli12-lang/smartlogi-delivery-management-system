from sqlalchemy.orm import Session

from app.modules.clients import repository
from app.modules.clients.models import Client
from app.modules.clients.schemas import ClientCreate, ClientUpdate


def get_client(db: Session, client_id: int) -> Client:
    client = repository.get_client_by_id(db, client_id)
    if client is None:
        raise ValueError("Client not found")
    return client


def get_clients(db: Session) -> list[Client]:
    return repository.get_all_clients(db)


def create_client(
    db: Session, client_data: ClientCreate, user_id: int
) -> Client:
    if repository.get_client_by_user_id(db, user_id) is not None:
        raise ValueError("Client profile already exists for this user")

    data = client_data.model_dump()
    data["user_id"] = user_id
    client = repository.create_client(db, data)
    db.commit()
    db.refresh(client)
    return client


def update_client(
    db: Session, client_id: int, client_data: ClientUpdate
) -> Client:
    client = get_client(db, client_id)
    updated = repository.update_client(
        db, client, client_data.model_dump(exclude_unset=True)
    )
    db.commit()
    db.refresh(updated)
    return updated


def delete_client(db: Session, client_id: int) -> None:
    client = get_client(db, client_id)
    repository.delete_client(db, client)
    db.commit()