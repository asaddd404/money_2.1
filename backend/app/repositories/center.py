"""Center repository."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.center import Center


class CenterRepository:
    """Center data access."""

    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_id(self, center_id: int) -> Center | None:
        result = await self.db.execute(select(Center).where(Center.id == center_id))
        return result.scalar_one_or_none()

    async def get_by_slug(self, slug: str) -> Center | None:
        result = await self.db.execute(select(Center).where(Center.slug == slug))
        return result.scalar_one_or_none()

    async def get_first(self) -> Center | None:
        result = await self.db.execute(select(Center).limit(1))
        return result.scalar_one_or_none()

    async def create(self, center: Center) -> Center:
        self.db.add(center)
        await self.db.flush()
        await self.db.refresh(center)
        return center
