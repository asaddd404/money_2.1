"""User routes: profile, list, detail, update."""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.user import User
from app.api.dependencies.auth import get_current_user, require_roles, CurrentUser
from app.api.dependencies.db import get_db
from app.schemas.user import UserResponse, UserUpdate
from app.schemas.common import PaginationParams, PaginatedResponse
from app.services.user_service import UserService
from app.repositories.user import UserRepository

router = APIRouter()


@router.get("/me", response_model=UserResponse)
async def profile(current_user: CurrentUser):
    return current_user


@router.patch("/me", response_model=UserResponse)
async def update_profile(
    data: UserUpdate,
    current_user: CurrentUser,
    db: AsyncSession = Depends(get_db),
):
    service = UserService(db)
    user = await service.get_by_id(current_user.id)
    return await service.update(user, data)


@router.get("", response_model=PaginatedResponse[UserResponse])
async def list_users(
    current_user: CurrentUser,
    db: AsyncSession = Depends(get_db),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    role: str | None = Query(None),
    _: User = Depends(require_roles("manager", "admin")),
):
    repo = UserRepository(db)
    skip = (page - 1) * page_size
    center_id = current_user.center_id if current_user.role != "admin" else None
    items, total = await repo.list_users(
        skip=skip,
        limit=page_size,
        role=role,
        center_id=center_id,
    )
    return PaginatedResponse(items=[UserResponse.model_validate(u) for u in items], total=total, page=page, page_size=page_size)


@router.get("/{user_id}", response_model=UserResponse)
async def get_user(
    user_id: int,
    current_user: CurrentUser,
    db: AsyncSession = Depends(get_db),
    _: User = Depends(require_roles("manager", "admin")),
):
    repo = UserRepository(db)
    user = await repo.get_by_id(user_id)
    if not user:
        from app.utils.exceptions import NotFoundError
        raise NotFoundError("User not found")
    return UserResponse.model_validate(user)
