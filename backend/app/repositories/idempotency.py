"""Idempotency key repository."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.idempotency_key import IdempotencyKey


class IdempotencyRepository:
    """Idempotency key data access."""

    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_key(self, key: str) -> IdempotencyKey | None:
        result = await self.db.execute(
            select(IdempotencyKey).where(IdempotencyKey.key == key)
        )
        return result.scalar_one_or_none()

    async def create(self, ik: IdempotencyKey) -> IdempotencyKey:
        self.db.add(ik)
        await self.db.flush()
        await self.db.refresh(ik)
        return ik
