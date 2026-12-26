from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.authorization import require_roles
from app.core.dependencies import get_current_user, get_db
from app.core.security import create_access_token
from app.modules.authentication import service
from app.modules.authentication.models import User, UserRole
from app.modules.authentication.schemas import (
  LoginResponse,
  UserCreate,
  UserLogin,
  UserResponse,
)

auth_router = APIRouter(prefix="/auth", tags=["Authentication"])

@auth_router.post("/register", status_code=status.HTTP_201_CREATED)
def register(user_data : UserCreate, db: Session = Depends(get_db)) -> UserResponse:
  try:
    user = service.register_user(db, user_data)
  except ValueError:
    raise HTTPException(
      status_code=status.HTTP_409_CONFLICT,
      detail="Email already registered"
    )
  return user

@auth_router.post("/login", status_code=status.HTTP_200_OK)
def login(user_data: UserLogin, db: Session = Depends(get_db)) -> LoginResponse:
  try:
    user = service.login_user(db, user_data.email, user_data.password)
  except ValueError:
    raise HTTPException(
      status_code=status.HTTP_401_UNAUTHORIZED,
      detail="Incorrect password or email"
    )
  user_response = UserResponse.model_validate(user)
  return LoginResponse(
    **user_response.model_dump(),
    access_token=create_access_token(subject=str(user.id)),
  )


@auth_router.get("/me", status_code=status.HTTP_200_OK, response_model=UserResponse)
def get_me(current_user: User = Depends(get_current_user)) -> UserResponse:
  return current_user

@auth_router.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete(
  user_id: int,
  db: Session = Depends(get_db),
  _current_user: User = Depends(require_roles(UserRole.LOGISTICS_MANAGER)),
) -> None:
  try:
    service.delete_user(db, user_id)
  except ValueError:
    raise HTTPException(
      status_code=status.HTTP_404_NOT_FOUND,
      detail="User not found"
    )