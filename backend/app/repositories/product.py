"""Product repository."""

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.product import Product


class ProductRepository:
    """Product data access."""

    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_id(self, product_id: int) -> Product | None:
        result = await self.db.execute(select(Product).where(Product.id == product_id))
        return result.scalar_one_or_none()

    async def create(self, product: Product) -> Product:
        self.db.add(product)
        await self.db.flush()
        await self.db.refresh(product)
        return product

    async def update(self, product: Product) -> Product:
        await self.db.flush()
        await self.db.refresh(product)
        return product

    async def delete(self, product: Product) -> None:
        await self.db.delete(product)

    async def list_products(
        self,
        *,
        skip: int = 0,
        limit: int = 20,
        center_id: int | None = None,
    ) -> tuple[list[Product], int]:
        q = select(Product)
        count_q = select(func.count(Product.id))
        if center_id is not None:
            q = q.where(Product.center_id == center_id)
            count_q = count_q.where(Product.center_id == center_id)
        total = (await self.db.execute(count_q)).scalar() or 0
        result = await self.db.execute(
            q.order_by(Product.id.desc()).offset(skip).limit(limit)
        )
        return list(result.scalars().all()), total
