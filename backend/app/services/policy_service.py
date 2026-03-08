"""Teacher policy service."""

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.teacher_policy import TeacherPolicy
from app.repositories.policy import PolicyRepository
from app.schemas.policy import PolicyUpdate
from app.utils.exceptions import NotFoundError


class PolicyService:
    """Policy (teacher limits, rules) business logic."""

    def __init__(self, db: AsyncSession):
        self.db = db
        self.repo = PolicyRepository(db)

    async def get_by_key(self, key: str) -> TeacherPolicy:
        policy = await self.repo.get_by_key(key)
        if not policy:
            raise NotFoundError("Policy not found")
        return policy

    async def list_all(self) -> list[TeacherPolicy]:
        return await self.repo.list_all()

    async def update(self, key: str, data: PolicyUpdate) -> TeacherPolicy:
        policy = await self.repo.get_or_create(key, default_value=data.value)
        policy.value = data.value
        return await self.repo.update(policy)
