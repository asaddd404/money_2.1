"""Authentication and authorization dependencies."""

from typing import Annotated

from fastapi import Depends, Header, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies.db import get_db
from app.core.security import decode_token
from app.models.user import User
from app.repositories.user import UserRepository
from app.utils.exceptions import UnauthorizedError, ForbiddenError

REQUIRED_ROLES = {
    "student": {"student"},
    "teacher": {"teacher", "manager", "admin"},
    "manager": {"manager", "admin"},
    "admin": {"admin"},
}


async def get_current_user(
    authorization: Annotated[str | None, Header()] = None,
    db: AsyncSession = Depends(get_db),
) -> User:
    """Extract and validate JWT, return current user."""
    if not authorization or not authorization.startswith("Bearer "):
        raise UnauthorizedError("Missing or invalid authorization header")
    token = authorization.split()[1]
    payload = decode_token(token)
    if not payload or payload.get("type") != "access":
        raise UnauthorizedError("Invalid or expired token")
    user_id = payload.get("sub")
    if not user_id:
        raise UnauthorizedError("Invalid token payload")
    repo = UserRepository(db)
    user = await repo.get_by_id(int(user_id))
    if not user:
        raise UnauthorizedError("User not found")
    if not user.is_active:
        raise UnauthorizedError("User is deactivated")
    return user


async def get_current_user_optional(
    authorization: Annotated[str | None, Header()] = None,
    db: AsyncSession = Depends(get_db),
) -> User | None:
    """Return current user if authenticated, else None."""
    if not authorization or not authorization.startswith("Bearer "):
        return None
    token = authorization.split()[1]
    payload = decode_token(token)
    if not payload or payload.get("type") != "access":
        return None
    user_id = payload.get("sub")
    if not user_id:
        return None
    repo = UserRepository(db)
    user = await repo.get_by_id(int(user_id))
    if not user or not user.is_active:
        return None
    return user


def require_roles(*roles: str):
    """Dependency factory to require specific roles."""

    async def _require_roles(
        current_user: User = Depends(get_current_user),
    ) -> User:
        allowed = set()
        for r in roles:
            allowed.update(REQUIRED_ROLES.get(r, {r}))
        if current_user.role not in allowed:
            raise ForbiddenError("Insufficient permissions")
        return current_user

    return _require_roles


CurrentUser = Annotated[User, Depends(get_current_user)]
CurrentUserOptional = Annotated[User | None, Depends(get_current_user_optional)]
