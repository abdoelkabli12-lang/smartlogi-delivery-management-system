from sqlalchemy.orm import Session
from app.modules.authentication.schemas import UserCreate
import app.modules.authentication.repository as re
import app.core.security as sec
from app.modules.authentication.models import User, UserRole


def register_user(db: Session, user_data: UserCreate) -> User:
  user  = re.get_user_by_email(db, user_data.email)
  if user is not None:
    raise ValueError
  hashed_pass = sec.hash_password(user_data.password)
  user_dict = user_data.model_dump()
  user_dict['hashed_password'] = hashed_pass
  user_dict['role'] = UserRole.SENDER
  user_dict.pop("password")
  user_obj = re.create_user(db, user_dict)
  db.commit()
  db.refresh(user_obj)
  return user_obj

def login_user(db: Session, email: str, password: str) -> User:
  user  = re.get_user_by_email(db, email)
  if user is None or not sec.verify_password(password, user.hashed_password) or not user.is_active:
      raise ValueError
  return user

def delete_user(db: Session, user_id: int) -> None:
    user = re.get_user_by_id(db, user_id)

    if user is None:
        raise ValueError("User not found")

    db.delete(user)
    db.commit()