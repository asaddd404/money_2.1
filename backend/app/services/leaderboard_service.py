"""Leaderboard service - daily, weekly, monthly, all-time."""

from datetime import datetime, timedelta, timezone

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.wallet import Wallet, WalletTransaction
from app.models.user import User
from app.models.enrollment import Enrollment, EnrollmentStatus


class LeaderboardService:
    """Leaderboard calculated from award transactions."""

    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_leaderboard(
        self,
        period: str,
        center_id: int | None = None,
        group_id: int | None = None,
        limit: int = 50,
    ) -> list[dict]:
        now = datetime.now(timezone.utc)
        if period == "daily":
            start = datetime.combine(now.date(), datetime.min.time()).replace(tzinfo=timezone.utc)
        elif period == "weekly":
            start = now - timedelta(days=7)
        elif period == "monthly":
            start = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        elif period == "all-time":
            start = datetime(2000, 1, 1, tzinfo=timezone.utc)
        else:
            start = now - timedelta(days=7)

        subq = (
            select(
                Wallet.user_id,
                func.sum(WalletTransaction.amount).label("total"),
            )
            .join(WalletTransaction, Wallet.id == WalletTransaction.wallet_id)
            .where(
                WalletTransaction.type == "award",
                WalletTransaction.amount > 0,
                WalletTransaction.created_at >= start,
            )
            .group_by(Wallet.user_id)
        )
        if group_id:
            students_in_group = select(Enrollment.student_id).where(
                Enrollment.group_id == group_id,
                Enrollment.status == EnrollmentStatus.APPROVED,
            )
            subq = subq.where(Wallet.user_id.in_(students_in_group))

        subq = subq.subquery()
        q = (
            select(User.id, User.full_name, User.avatar_url, subq.c.total)
            .join(subq, User.id == subq.c.user_id)
            .order_by(subq.c.total.desc())
            .limit(limit)
        )
        if center_id:
            q = q.where(User.center_id == center_id)
        result = await self.db.execute(q)
        rows = result.all()
        entries = []
        for i, row in enumerate(rows, 1):
            entries.append({
                "rank": i,
                "user_id": row.id,
                "full_name": row.full_name,
                "total_coins": float(row.total or 0),
                "avatar_url": row.avatar_url,
            })
        return entries
