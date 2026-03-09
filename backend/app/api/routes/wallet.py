"""Wallet routes: my wallet, transaction history."""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies.auth import require_roles, CurrentUser
from app.api.dependencies.db import get_db
from app.models.user import User
from app.schemas.wallet import WalletResponse, TransactionResponse
from app.schemas.common import PaginatedResponse
from app.services.wallet_service import WalletService

router = APIRouter()


@router.get("", response_model=WalletResponse)
async def my_wallet(
    current_user: CurrentUser,
    db: AsyncSession = Depends(get_db),
    _: User = Depends(require_roles("student", "teacher", "manager", "admin")),
):
    service = WalletService(db)
    wallet = await service.get_or_create_wallet(current_user.id)
    return WalletResponse.model_validate(wallet)


@router.get("/transactions", response_model=PaginatedResponse[TransactionResponse])
async def transaction_history(
    current_user: CurrentUser,
    db: AsyncSession = Depends(get_db),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
):
    service = WalletService(db)
    skip = (page - 1) * page_size
    items, total = await service.get_transactions(current_user.id, skip=skip, limit=page_size)
    return PaginatedResponse(
        items=[TransactionResponse.model_validate(t) for t in items],
        total=total,
        page=page,
        page_size=page_size,
    )
