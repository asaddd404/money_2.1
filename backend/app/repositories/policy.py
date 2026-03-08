"""Teacher policy repository."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.teacher_policy import TeacherPolicy


class PolicyRepository:
    """Policy data access."""

    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_key(self, key: str) -> TeacherPolicy | None:
        result = await self.db.execute(
            select(TeacherPolicy).where(TeacherPolicy.key == key)
        )
        return result.scalar_one_or_none()

    async def get_or_create(self, key: str, default_value: str = "", description: str | None = None) -> TeacherPolicy:
        policy = await self.get_by_key(key)
        if policy:
            return policy
        policy = TeacherPolicy(key=key, value=default_value, description=description)
        self.db.add(policy)
        await self.db.flush()
        await self.db.refresh(policy)
        return policy

    async def list_all(self) -> list[TeacherPolicy]:
        result = await self.db.execute(select(TeacherPolicy).order_by(TeacherPolicy.key))
        return list(result.scalars().all())

    async def update(self, policy: TeacherPolicy) -> TeacherPolicy:
        await self.db.flush()
        await self.db.refresh(policy)
        return policy
