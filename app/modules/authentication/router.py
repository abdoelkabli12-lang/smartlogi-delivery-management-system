from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.dependencies import get_db
from app.modules.authentication.schemas import UserCreate, UserResponse, UserLogin
from app.modules.authentication import service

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
def login(user_data: UserLogin, db: Session = Depends(get_db)) -> UserResponse :
  try:
    user = service.login_user(db, user_data.email, user_data.password)
  except ValueError:
    raise HTTPException(
      status_code=status.HTTP_401_UNAUTHORIZED,
      detail="Incorrect password or email"
    )
  return user

@auth_router.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete(user_id: int, db: Session = Depends(get_db)) -> None:
  try:
    service.delete_user(db, user_id)
  except ValueError:
    raise HTTPException(
      status_code=status.HTTP_404_NOT_FOUND,
      detail="User not found"
    )