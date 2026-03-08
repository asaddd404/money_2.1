"""Enrollment routes: request, approve, reject, list."""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies.auth import get_current_user, require_roles, CurrentUser
from app.api.dependencies.db import get_db
from app.schemas.enrollment import EnrollmentCreate, EnrollmentResponse, EnrollmentWithDetails, EnrollmentAction
from app.services.enrollment_service import EnrollmentService
from app.repositories.enrollment import EnrollmentRepository

router = APIRouter()


@router.post("", response_model=EnrollmentResponse)
async def request_enrollment(
    data: EnrollmentCreate,
    current_user: CurrentUser = Depends(require_roles("student")),
    db: AsyncSession = Depends(get_db),
):
    service = EnrollmentService(db)
    enrollment = await service.request_enrollment(current_user.id, data)
    return EnrollmentResponse.model_validate(enrollment)


@router.post("/approve/{enrollment_id}", response_model=EnrollmentResponse)
async def approve_enrollment(
    enrollment_id: int,
    current_user: CurrentUser = Depends(require_roles("teacher", "manager", "admin")),
    db: AsyncSession = Depends(get_db),
):
    service = EnrollmentService(db)
    enrollment = await service.approve(enrollment_id, current_user.id, current_user.role)
    return EnrollmentResponse.model_validate(enrollment)


@router.post("/reject/{enrollment_id}", response_model=EnrollmentResponse)
async def reject_enrollment(
    enrollment_id: int,
    current_user: CurrentUser = Depends(require_roles("teacher", "manager", "admin")),
    db: AsyncSession = Depends(get_db),
):
    service = EnrollmentService(db)
    enrollment = await service.reject(enrollment_id, current_user.id, current_user.role)
    return EnrollmentResponse.model_validate(enrollment)


@router.get("", response_model=list[EnrollmentWithDetails])
async def list_enrollments(
    current_user: CurrentUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
    mine_only: bool = Query(True, description="Only my enrollments"),
    group_id: int | None = Query(None),
    status: str | None = Query(None),
):
    repo = EnrollmentRepository(db)
    if current_user.role == "student" or mine_only:
        enrollments = await repo.list_by_student(current_user.id)
    elif current_user.role == "teacher":
        enrollments = await repo.list_pending_for_teacher(current_user.id)
        if status and status != "pending":
            enrollments = await repo.list_by_student(0)
            enrollments = [e for e in enrollments if e.group and e.group.teacher_id == current_user.id]
    else:
        enrollments = []
        if group_id:
            enrollments = await repo.list_pending_for_group(group_id)
    result = []
    for e in enrollments:
        result.append(EnrollmentWithDetails(
            **EnrollmentResponse.model_validate(e).model_dump(),
            student_name=e.student.full_name if e.student else None,
            group_name=e.group.name if e.group else None,
        ))
    return result
