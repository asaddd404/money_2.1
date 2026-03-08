"""Review service."""

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.review import Review
from app.repositories.review import ReviewRepository
from app.repositories.product import ProductRepository
from app.schemas.review import ReviewCreate
from app.utils.exceptions import NotFoundError


class ReviewService:
    """Review business logic."""

    def __init__(self, db: AsyncSession):
        self.db = db
        self.repo = ReviewRepository(db)
        self.product_repo = ProductRepository(db)

    async def create(self, user_id: int, data: ReviewCreate) -> Review:
        product = await self.product_repo.get_by_id(data.product_id)
        if not product:
            raise NotFoundError("Product not found")
        review = Review(
            user_id=user_id,
            product_id=data.product_id,
            rating=data.rating,
            comment=data.comment,
        )
        return await self.repo.create(review)

    async def list_by_product(
        self,
        product_id: int,
        *,
        skip: int = 0,
        limit: int = 20,
    ) -> tuple[list[Review], int]:
        return await self.repo.list_by_product(
            product_id,
            skip=skip,
            limit=limit,
        )

    async def list_recent(self, limit: int = 10) -> list[Review]:
        return await self.repo.list_recent(limit=limit)
