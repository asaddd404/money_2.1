"""Review repository."""

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.review import Review


class ReviewRepository:
    """Review data access."""

    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, review: Review) -> Review:
        self.db.add(review)
        await self.db.flush()
        await self.db.refresh(review)
        return review

    async def list_by_product(
        self,
        product_id: int,
        *,
        skip: int = 0,
        limit: int = 20,
    ) -> tuple[list[Review], int]:
        count_q = select(func.count(Review.id)).where(Review.product_id == product_id)
        total = (await self.db.execute(count_q)).scalar() or 0
        result = await self.db.execute(
            select(Review)
            .where(Review.product_id == product_id)
            .options(selectinload(Review.user))
            .order_by(Review.created_at.desc())
            .offset(skip)
            .limit(limit)
        )
        return list(result.scalars().unique().all()), total

    async def list_recent(self, limit: int = 10) -> list[Review]:
        result = await self.db.execute(
            select(Review)
            .options(selectinload(Review.user))
            .order_by(Review.created_at.desc())
            .limit(limit)
        )
        return list(result.scalars().unique().all())
