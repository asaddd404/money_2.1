"""Enrollment repository."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.enrollment import Enrollment, EnrollmentStatus
from app.models.group import Group


class EnrollmentRepository:
    """Enrollment data access."""

    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_id(self, enrollment_id: int) -> Enrollment | None:
        result = await self.db.execute(
            select(Enrollment)
            .where(Enrollment.id == enrollment_id)
            .options(
                selectinload(Enrollment.student),
                selectinload(Enrollment.group),
            )
        )
        return result.scalar_one_or_none()

    async def create(self, enrollment: Enrollment) -> Enrollment:
        self.db.add(enrollment)
        await self.db.flush()
        await self.db.refresh(enrollment)
        return enrollment

    async def update(self, enrollment: Enrollment) -> Enrollment:
        await self.db.flush()
        await self.db.refresh(enrollment)
        return enrollment

    async def exists(self, student_id: int, group_id: int) -> bool:
        result = await self.db.execute(
            select(Enrollment.id).where(
                Enrollment.student_id == student_id,
                Enrollment.group_id == group_id,
            )
        )
        return result.scalar_one_or_none() is not None

    async def list_pending_for_group(self, group_id: int) -> list[Enrollment]:
        result = await self.db.execute(
            select(Enrollment)
            .where(
                Enrollment.group_id == group_id,
                Enrollment.status == EnrollmentStatus.PENDING,
            )
            .options(selectinload(Enrollment.student), selectinload(Enrollment.group))
            .order_by(Enrollment.created_at.desc())
        )
        return list(result.scalars().unique().all())

    async def list_pending_for_teacher(self, teacher_id: int) -> list[Enrollment]:
        """Only pending enrollments for teacher's groups."""
        result = await self.db.execute(
            select(Enrollment)
            .join(Group)
            .where(
                Group.teacher_id == teacher_id,
                Enrollment.status == EnrollmentStatus.PENDING,
            )
            .options(selectinload(Enrollment.student), selectinload(Enrollment.group))
            .order_by(Enrollment.created_at.desc())
        )
        return list(result.scalars().unique().all())

    async def list_all_for_teacher(self, teacher_id: int) -> list[Enrollment]:
        """All enrollments (all statuses) for teacher's groups."""
        result = await self.db.execute(
            select(Enrollment)
            .join(Group)
            .where(Group.teacher_id == teacher_id)
            .options(selectinload(Enrollment.student), selectinload(Enrollment.group))
            .order_by(Enrollment.created_at.desc())
        )
        return list(result.scalars().unique().all())

    async def list_by_student(self, student_id: int) -> list[Enrollment]:
        result = await self.db.execute(
            select(Enrollment)
            .where(Enrollment.student_id == student_id)
            .options(selectinload(Enrollment.student), selectinload(Enrollment.group))
            .order_by(Enrollment.created_at.desc())
        )
        return list(result.scalars().unique().all())

    async def list_all(self, skip: int = 0, limit: int = 200) -> list[Enrollment]:
        """All enrollments — for manager/admin."""
        result = await self.db.execute(
            select(Enrollment)
            .options(selectinload(Enrollment.student), selectinload(Enrollment.group))
            .order_by(Enrollment.created_at.desc())
            .offset(skip)
            .limit(limit)
        )
        return list(result.scalars().unique().all())
