from collections.abc import Callable

from fastapi import Depends, HTTPException, status

from app.core.dependencies import get_current_user
from app.modules.authentication.models import User, UserRole


def require_roles(*roles: UserRole) -> Callable[..., User]:
    def role_dependency(
        current_user: User = Depends(get_current_user),
    ) -> User:
        if current_user.role not in roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient permissions",
            )
        return current_user

    return role_dependency


def require_owner_or_manager(
    current_user: User,
    owner_user_id: int | None,
) -> None:
    if (
        current_user.role != UserRole.LOGISTICS_MANAGER
        and current_user.id != owner_user_id
    ):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Insufficient permissions",
        )
