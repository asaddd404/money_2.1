"""Enrollment service."""

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.enrollment import Enrollment, EnrollmentStatus
from app.models.group import Group
from app.repositories.enrollment import EnrollmentRepository
from app.repositories.group import GroupRepository
from app.schemas.enrollment import EnrollmentCreate
from app.utils.exceptions import NotFoundError, ConflictError, ForbiddenError


class EnrollmentService:
    """Enrollment business logic."""

    def __init__(self, db: AsyncSession):
        self.db = db
        self.repo = EnrollmentRepository(db)
        self.group_repo = GroupRepository(db)

    async def request_enrollment(self, student_id: int, data: EnrollmentCreate) -> Enrollment:
        group = await self.group_repo.get_by_id(data.group_id)
        if not group:
            raise NotFoundError("Group not found")
        exists = await self.repo.exists(student_id, data.group_id)
        if exists:
            raise ConflictError("Already enrolled or pending")
        enrollment = Enrollment(
            student_id=student_id,
            group_id=data.group_id,
            status=EnrollmentStatus.PENDING,
        )
        return await self.repo.create(enrollment)

    async def approve(self, enrollment_id: int, approver_id: int, approver_role: str) -> Enrollment:
        enrollment = await self.repo.get_by_id(enrollment_id)
        if not enrollment:
            raise NotFoundError("Enrollment not found")
        if enrollment.status != EnrollmentStatus.PENDING:
            raise ConflictError("Enrollment already processed")
        group = await self.group_repo.get_by_id(enrollment.group_id)
        if not group:
            raise NotFoundError("Group not found")
        if approver_role == "teacher" and group.teacher_id != approver_id:
            raise ForbiddenError("Only group teacher can approve")
        enrollment.status = EnrollmentStatus.APPROVED
        return await self.repo.update(enrollment)

    async def reject(self, enrollment_id: int, rejector_id: int, rejector_role: str) -> Enrollment:
        enrollment = await self.repo.get_by_id(enrollment_id)
        if not enrollment:
            raise NotFoundError("Enrollment not found")
        if enrollment.status != EnrollmentStatus.PENDING:
            raise ConflictError("Enrollment already processed")
        group = await self.group_repo.get_by_id(enrollment.group_id)
        if not group:
            raise NotFoundError("Group not found")
        if rejector_role == "teacher" and group.teacher_id != rejector_id:
            raise ForbiddenError("Only group teacher can reject")
        enrollment.status = EnrollmentStatus.REJECTED
        return await self.repo.update(enrollment)
