from collections.abc import Generator

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.core import security
from app.core.database import SessionLocal
from app.modules.authentication import repository
from app.modules.authentication.models import User

bearer_scheme = HTTPBearer(auto_error=False)


def get_db () -> Generator[Session, None, None]:
  try:
    db = SessionLocal()
    yield db
  finally:
    db.close()


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
    db: Session = Depends(get_db),
) -> User:
    unauthorized = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid or missing authentication credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    if credentials is None:
        raise unauthorized

    try:
        subject = security.decode_access_token(credentials.credentials)
        user_id = int(subject)
    except (jwt.InvalidTokenError, ValueError):
        raise unauthorized from None

    user = repository.get_user_by_id(db, user_id)
    if user is None or not user.is_active:
        raise unauthorized
    return user