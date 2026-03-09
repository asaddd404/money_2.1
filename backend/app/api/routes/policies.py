"""Teacher policy routes: list, update."""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies.auth import require_roles, CurrentUser
from app.api.dependencies.db import get_db
from app.models.user import User
from app.schemas.policy import PolicyResponse, PolicyUpdate
from app.services.policy_service import PolicyService

router = APIRouter()


@router.get("", response_model=list[PolicyResponse])
async def list_policies(
    current_user: CurrentUser,
    db: AsyncSession = Depends(get_db),
    _: User = Depends(require_roles("admin")),
):
    service = PolicyService(db)
    items = await service.list_all()
    return [PolicyResponse.model_validate(p) for p in items]


@router.get("/{key}", response_model=PolicyResponse)
async def get_policy(
    key: str,
    current_user: CurrentUser,
    db: AsyncSession = Depends(get_db),
    _: User = Depends(require_roles("admin")),
):
    service = PolicyService(db)
    policy = await service.get_by_key(key)
    return PolicyResponse.model_validate(policy)


@router.patch("/{key}", response_model=PolicyResponse)
async def update_policy(
    key: str,
    data: PolicyUpdate,
    current_user: CurrentUser,
    db: AsyncSession = Depends(get_db),
    _: User = Depends(require_roles("admin")),
):
    service = PolicyService(db)
    policy = await service.update(key, data)
    return PolicyResponse.model_validate(policy)
