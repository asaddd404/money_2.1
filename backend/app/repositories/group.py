"""Group repository."""

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.enrollment import Enrollment, EnrollmentStatus
from app.models.group import Group


class GroupRepository:
    """Group data access."""

    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_id(self, group_id: int) -> Group | None:
        result = await self.db.execute(
            select(Group)
            .where(Group.id == group_id)
            .options(selectinload(Group.teacher), selectinload(Group.center))
        )
        return result.scalar_one_or_none()

    async def create(self, group: Group) -> Group:
        self.db.add(group)
        await self.db.flush()
        await self.db.refresh(group)
        return group

    async def update(self, group: Group) -> Group:
        await self.db.flush()
        await self.db.refresh(group)
        return group

    async def delete(self, group: Group) -> None:
        await self.db.delete(group)

    async def list_groups(
        self,
        *,
        skip: int = 0,
        limit: int = 20,
        teacher_id: int | None = None,
        center_id: int | None = None,
        is_active: bool | None = None,
    ) -> tuple[list[Group], int]:
        q = select(Group)
        count_q = select(func.count(Group.id))
        if teacher_id is not None:
            q = q.where(Group.teacher_id == teacher_id)
            count_q = count_q.where(Group.teacher_id == teacher_id)
        if center_id is not None:
            q = q.where(Group.center_id == center_id)
            count_q = count_q.where(Group.center_id == center_id)
        if is_active is not None:
            q = q.where(Group.is_active == is_active)
            count_q = count_q.where(Group.is_active == is_active)
        total = (await self.db.execute(count_q)).scalar() or 0
        result = await self.db.execute(
            q.options(selectinload(Group.teacher))
            .order_by(Group.id.desc())
            .offset(skip)
            .limit(limit)
        )
        return list(result.scalars().unique().all()), total

    async def count_students(self, group_id: int) -> int:
        result = await self.db.execute(
            select(func.count(Enrollment.id)).where(
                Enrollment.group_id == group_id,
                Enrollment.status == EnrollmentStatus.APPROVED,
            )
        )
        return result.scalar() or 0
