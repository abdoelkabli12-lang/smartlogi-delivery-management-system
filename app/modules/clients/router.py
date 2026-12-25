from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.modules.clients import service
from app.modules.clients.schemas import ClientCreate, ClientResponse, ClientUpdate

client_router = APIRouter(prefix="/clients", tags=["Clients"])


@client_router.get("/", response_model=list[ClientResponse])
def get_clients(db: Session = Depends(get_db)) -> list[ClientResponse]:
    return service.get_clients(db)


@client_router.get("/{client_id}", response_model=ClientResponse)
def get_client(client_id: int, db: Session = Depends(get_db)) -> ClientResponse:
    try:
        return service.get_client(db, client_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Client not found",
        )


@client_router.post(
    "/", response_model=ClientResponse, status_code=status.HTTP_201_CREATED
)
def create_client(
    client_data: ClientCreate,
    user_id: int,
    db: Session = Depends(get_db),
) -> ClientResponse:
    try:
        return service.create_client(db, client_data, user_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Client profile already exists for this user",
        )


@client_router.patch("/{client_id}", response_model=ClientResponse)
def update_client(
    client_id: int,
    client_data: ClientUpdate,
    db: Session = Depends(get_db),
) -> ClientResponse:
    try:
        return service.update_client(db, client_id, client_data)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Client not found",
        )


@client_router.delete(
    "/{client_id}", status_code=status.HTTP_204_NO_CONTENT
)
def delete_client(client_id: int, db: Session = Depends(get_db)) -> None:
    try:
        service.delete_client(db, client_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Client not found",
        )