"""Audit log service."""

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.audit_log import AuditLog
from app.repositories.audit import AuditRepository
from app.utils.exceptions import NotFoundError


class AuditService:
    """Audit log business logic."""

    def __init__(self, db: AsyncSession):
        self.db = db
        self.repo = AuditRepository(db)

    async def log(
        self,
        user_id: int | None,
        action: str,
        resource_type: str | None = None,
        resource_id: str | None = None,
        details: str | None = None,
        ip_address: str | None = None,
    ) -> AuditLog:
        entry = AuditLog(
            user_id=user_id,
            action=action,
            resource_type=resource_type,
            resource_id=resource_id,
            details=details,
            ip_address=ip_address,
        )
        return await self.repo.create(entry)

    async def list_logs(
        self,
        *,
        skip: int = 0,
        limit: int = 50,
        user_id: int | None = None,
    ) -> tuple[list[AuditLog], int]:
        return await self.repo.list_logs(
            skip=skip,
            limit=limit,
            user_id=user_id,
        )
