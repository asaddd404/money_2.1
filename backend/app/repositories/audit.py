"""Audit log repository."""

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.audit_log import AuditLog


class AuditRepository:
    """Audit log data access."""

    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, log: AuditLog) -> AuditLog:
        self.db.add(log)
        await self.db.flush()
        await self.db.refresh(log)
        return log

    async def list_logs(
        self,
        *,
        skip: int = 0,
        limit: int = 50,
        user_id: int | None = None,
    ) -> tuple[list[AuditLog], int]:
        q = select(AuditLog)
        count_q = select(func.count(AuditLog.id))
        if user_id is not None:
            q = q.where(AuditLog.user_id == user_id)
            count_q = count_q.where(AuditLog.user_id == user_id)
        total = (await self.db.execute(count_q)).scalar() or 0
        result = await self.db.execute(
            q.order_by(AuditLog.id.desc()).offset(skip).limit(limit)
        )
        return list(result.scalars().all()), total
