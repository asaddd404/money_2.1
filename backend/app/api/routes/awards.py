"""Award routes: create award, award history."""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies.auth import get_current_user, require_roles, CurrentUser
from app.api.dependencies.db import get_db
from app.schemas.award import AwardCreate, AwardResponse
from app.services.award_service import AwardService
from app.repositories.wallet import WalletRepository

router = APIRouter()


@router.post("", response_model=AwardResponse)
async def create_award(
    data: AwardCreate,
    current_user: CurrentUser = Depends(require_roles("teacher")),
    db: AsyncSession = Depends(get_db),
):
    service = AwardService(db)
    tx = await service.award_coins(current_user.id, data)
    return AwardResponse.model_validate(tx)


@router.get("/history", response_model=list[AwardResponse])
async def award_history(
    current_user: CurrentUser = Depends(require_roles("teacher")),
    db: AsyncSession = Depends(get_db),
    student_id: int | None = Query(None),
    limit: int = Query(50, le=100),
):
    wallet_repo = WalletRepository(db)
    from app.models.user import User
    if student_id:
        wallet = await wallet_repo.get_by_user_id(student_id)
    else:
        wallet = None
    if not wallet:
        return []
    from app.repositories.wallet import WalletRepository
    txs, _ = await wallet_repo.list_transactions(wallet.id, skip=0, limit=limit)
    award_txs = [t for t in txs if t.type == "award"]
    return [AwardResponse.model_validate(t) for t in award_txs]
