"""Auth routes: register, login, refresh, logout, me."""

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies.auth import CurrentUser, require_roles
from app.api.dependencies.db import get_db
from app.models.user import User
from app.schemas.auth import TokenPair, RefreshRequest, LogoutRequest
from app.schemas.user import UserCreate, UserCreateByAdmin, UserLogin, UserResponse
from app.services.auth_service import AuthService

router = APIRouter()


@router.post("/register", response_model=dict)
async def register(
    data: UserCreate,
    db: AsyncSession = Depends(get_db),
):
    """Public registration — always creates a student account."""
    service = AuthService(db)
    user, tokens = await service.register(data)
    return {
        "user": UserResponse.model_validate(user),
        "access_token": tokens.access_token,
        "refresh_token": tokens.refresh_token,
        "token_type": tokens.token_type,
    }


@router.post("/create-user", response_model=UserResponse)
async def create_user_by_admin(
    data: UserCreateByAdmin,
    current_user: CurrentUser,
    db: AsyncSession = Depends(get_db),
    _: User = Depends(require_roles("manager", "admin")),
):
    """Manager/Admin only — create teacher, manager, or admin accounts."""
    service = AuthService(db)
    user = await service.register_by_admin(data)
    return UserResponse.model_validate(user)


@router.post("/login", response_model=dict)
async def login(
    data: UserLogin,
    db: AsyncSession = Depends(get_db),
):
    service = AuthService(db)
    tokens = await service.login(data.email, data.password)
    return {
        "access_token": tokens.access_token,
        "refresh_token": tokens.refresh_token,
        "token_type": tokens.token_type,
    }


@router.post("/refresh", response_model=TokenPair)
async def refresh(
    data: RefreshRequest,
    db: AsyncSession = Depends(get_db),
):
    service = AuthService(db)
    return await service.refresh(data.refresh_token)


@router.post("/logout")
async def logout(
    data: LogoutRequest,
    db: AsyncSession = Depends(get_db),
):
    service = AuthService(db)
    await service.logout(data.refresh_token)
    return {"message": "Logged out"}


@router.get("/me", response_model=UserResponse)
async def me(current_user: CurrentUser):
    return current_user
