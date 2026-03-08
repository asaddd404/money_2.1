"""Leaderboard routes: daily, weekly, monthly, all-time."""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies.auth import get_current_user, CurrentUser
from app.api.dependencies.db import get_db
from app.schemas.leaderboard import LeaderboardResponse, LeaderboardEntry
from app.services.leaderboard_service import LeaderboardService

router = APIRouter()


@router.get("/{period}", response_model=LeaderboardResponse)
async def get_leaderboard(
    period: str,
    current_user: CurrentUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
    group_id: int | None = Query(None),
    limit: int = Query(50, le=100),
):
    if period not in ("daily", "weekly", "monthly", "all-time"):
        period = "weekly"
    service = LeaderboardService(db)
    center_id = current_user.center_id if current_user.role != "admin" else None
    entries = await service.get_leaderboard(
        period=period,
        center_id=center_id,
        group_id=group_id,
        limit=limit,
    )
    return LeaderboardResponse(
        period=period,
        entries=[LeaderboardEntry(**e) for e in entries],
    )
