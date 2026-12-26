from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.authorization import require_owner_or_manager, require_roles
from app.core.dependencies import get_db
from app.modules.authentication.models import User, UserRole
from app.modules.clients import service
from app.modules.clients.schemas import ClientCreate, ClientResponse, ClientUpdate

client_router = APIRouter(prefix="/clients", tags=["Clients"])


@client_router.get("/", response_model=list[ClientResponse])
def get_clients(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(UserRole.LOGISTICS_MANAGER, UserRole.SENDER)
    ),
) -> list[ClientResponse]:
    clients = service.get_clients(db)
    if current_user.role == UserRole.SENDER:
        return [client for client in clients if client.user_id == current_user.id]
    return clients


@client_router.get("/{client_id}", response_model=ClientResponse)
def get_client(
    client_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(UserRole.LOGISTICS_MANAGER, UserRole.SENDER)
    ),
) -> ClientResponse:
    try:
        client = service.get_client(db, client_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Client not found",
        )
    require_owner_or_manager(current_user, client.user_id)
    return client


@client_router.post(
    "/", response_model=ClientResponse, status_code=status.HTTP_201_CREATED
)
def create_client(
    client_data: ClientCreate,
    user_id: int | None = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(UserRole.LOGISTICS_MANAGER, UserRole.SENDER)
    ),
) -> ClientResponse:
    if current_user.role == UserRole.SENDER:
        target_user_id = current_user.id
    elif user_id is not None:
        target_user_id = user_id
    else:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="user_id is required when a manager creates a client profile",
        )
    try:
        return service.create_client(db, client_data, target_user_id)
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
    current_user: User = Depends(
        require_roles(UserRole.LOGISTICS_MANAGER, UserRole.SENDER)
    ),
) -> ClientResponse:
    try:
        client = service.get_client(db, client_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Client not found",
        )
    require_owner_or_manager(current_user, client.user_id)
    return service.update_client(db, client_id, client_data)


@client_router.delete(
    "/{client_id}", status_code=status.HTTP_204_NO_CONTENT
)
def delete_client(
    client_id: int,
    db: Session = Depends(get_db),
    _current_user: User = Depends(require_roles(UserRole.LOGISTICS_MANAGER)),
) -> None:
    try:
        service.delete_client(db, client_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Client not found",
        )