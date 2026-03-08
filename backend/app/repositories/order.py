"""Order repository."""

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.order import Order, OrderItem, OrderStatus


class OrderRepository:
    """Order data access."""

    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_id(self, order_id: int) -> Order | None:
        result = await self.db.execute(
            select(Order)
            .where(Order.id == order_id)
            .options(selectinload(Order.items).selectinload(OrderItem.product))
        )
        return result.scalar_one_or_none()

    async def create(self, order: Order, items: list[OrderItem]) -> Order:
        self.db.add(order)
        await self.db.flush()
        for item in items:
            item.order_id = order.id
            self.db.add(item)
        await self.db.flush()
        await self.db.refresh(order)
        return order

    async def update(self, order: Order) -> Order:
        await self.db.flush()
        await self.db.refresh(order)
        return order

    async def list_by_user(
        self,
        user_id: int,
        *,
        skip: int = 0,
        limit: int = 20,
    ) -> tuple[list[Order], int]:
        count_q = select(func.count(Order.id)).where(Order.user_id == user_id)
        total = (await self.db.execute(count_q)).scalar() or 0
        result = await self.db.execute(
            select(Order)
            .where(Order.user_id == user_id)
            .options(selectinload(Order.items).selectinload(OrderItem.product))
            .order_by(Order.id.desc())
            .offset(skip)
            .limit(limit)
        )
        return list(result.scalars().unique().all()), total

    async def list_orders(
        self,
        *,
        skip: int = 0,
        limit: int = 20,
        status: str | None = None,
    ) -> tuple[list[Order], int]:
        q = select(Order)
        count_q = select(func.count(Order.id))
        if status:
            q = q.where(Order.status == status)
            count_q = count_q.where(Order.status == status)
        total = (await self.db.execute(count_q)).scalar() or 0
        result = await self.db.execute(
            q.options(selectinload(Order.user), selectinload(Order.items))
            .order_by(Order.id.desc())
            .offset(skip)
            .limit(limit)
        )
        return list(result.scalars().unique().all()), total
