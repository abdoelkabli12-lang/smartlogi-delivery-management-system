from sqlalchemy.orm import Session
from sqlalchemy import select
from app.modules.authentication.models import User


def get_user_by_email(db: Session, email: str) -> User | None :
  user = select(User).where(User.email == email)
  return db.scalar(user)

def get_user_by_id(db: Session, user_id: int) -> User | None :
  user = select(User).where(User.id == user_id)
  return db.scalar(user)


def create_user(db: Session, user_data: dict) -> User :
  user = User(**user_data)
  db.add(user)
  return user

def delete_user(db: Session, user: User) -> None:
    db.delete(user)