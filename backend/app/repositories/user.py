"""User repository."""

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User


class UserRepository:
    """User data access."""

    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_id(self, user_id: int) -> User | None:
        result = await self.db.execute(select(User).where(User.id == user_id))
        return result.scalar_one_or_none()

    async def get_by_email(self, email: str) -> User | None:
        result = await self.db.execute(select(User).where(User.email == email))
        return result.scalar_one_or_none()

    async def create(self, user: User) -> User:
        self.db.add(user)
        await self.db.flush()
        await self.db.refresh(user)
        return user

    async def list_users(
        self,
        *,
        skip: int = 0,
        limit: int = 20,
        role: str | None = None,
        center_id: int | None = None,
    ) -> tuple[list[User], int]:
        q = select(User)
        count_q = select(func.count(User.id))
        if role:
            q = q.where(User.role == role)
            count_q = count_q.where(User.role == role)
        if center_id is not None:
            q = q.where(User.center_id == center_id)
            count_q = count_q.where(User.center_id == center_id)
        total = (await self.db.execute(count_q)).scalar() or 0
        result = await self.db.execute(
            q.order_by(User.id.desc()).offset(skip).limit(limit)
        )
        return list(result.scalars().unique().all()), total
