"""Group routes: create, list, detail, update, delete."""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies.auth import require_roles, CurrentUser
from app.api.dependencies.db import get_db
from app.models.user import User
from app.schemas.group import GroupCreate, GroupUpdate, GroupResponse, GroupWithTeacher
from app.schemas.common import PaginatedResponse
from app.services.group_service import GroupService
from app.repositories.group import GroupRepository

router = APIRouter()


@router.get("/public", response_model=list[GroupWithTeacher])
async def list_groups_public(
    db: AsyncSession = Depends(get_db),
):
    """Public endpoint — used on registration page. No auth required."""
    repo = GroupRepository(db)
    items, _ = await repo.list_groups(skip=0, limit=100, is_active=True)
    result = []
    for g in items:
        count = await repo.count_students(g.id)
        result.append(GroupWithTeacher(
            **GroupResponse.model_validate(g).model_dump(),
            teacher_name=g.teacher.full_name if g.teacher else None,
            student_count=count,
        ))
    return result


@router.post("", response_model=GroupResponse)
async def create_group(
    data: GroupCreate,
    current_user: CurrentUser,
    db: AsyncSession = Depends(get_db),
    _: User = Depends(require_roles("teacher", "manager", "admin")),
):
    service = GroupService(db)
    center_id = getattr(data, "center_id", None) or current_user.center_id
    group = await service.create(data, teacher_id=current_user.id, center_id=center_id)
    return GroupResponse.model_validate(group)


@router.get("", response_model=PaginatedResponse[GroupWithTeacher])
async def list_groups(
    current_user: CurrentUser,
    db: AsyncSession = Depends(get_db),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    teacher_id: int | None = Query(None),
):
    repo = GroupRepository(db)
    teacher_filter = teacher_id
    if current_user.role == "teacher":
        teacher_filter = current_user.id
    elif current_user.role not in ("manager", "admin"):
        teacher_filter = None
    center_id = current_user.center_id if current_user.role != "admin" else None
    skip = (page - 1) * page_size
    items, total = await repo.list_groups(
        teacher_id=teacher_filter,
        center_id=center_id,
        skip=skip,
        limit=page_size,
    )
    result = []
    for g in items:
        count = await repo.count_students(g.id)
        result.append(GroupWithTeacher(
            **GroupResponse.model_validate(g).model_dump(),
            teacher_name=g.teacher.full_name if g.teacher else None,
            student_count=count,
        ))
    return PaginatedResponse(items=result, total=total, page=page, page_size=page_size)


@router.get("/{group_id}", response_model=GroupWithTeacher)
async def get_group(
    group_id: int,
    current_user: CurrentUser,
    db: AsyncSession = Depends(get_db),
):
    service = GroupService(db)
    group = await service.get_by_id(group_id)
    repo = GroupRepository(db)
    count = await repo.count_students(group.id)
    return GroupWithTeacher(
        **GroupResponse.model_validate(group).model_dump(),
        teacher_name=group.teacher.full_name if group.teacher else None,
        student_count=count,
    )


@router.patch("/{group_id}", response_model=GroupResponse)
async def update_group(
    group_id: int,
    data: GroupUpdate,
    current_user: CurrentUser,
    db: AsyncSession = Depends(get_db),
    _: User = Depends(require_roles("teacher", "manager", "admin")),
):
    service = GroupService(db)
    group = await service.get_by_id(group_id)
    service.ensure_teacher_or_higher(current_user.role, group, current_user.id)
    return await service.update(group, data)


@router.delete("/{group_id}", status_code=204)
async def delete_group(
    group_id: int,
    current_user: CurrentUser,
    db: AsyncSession = Depends(get_db),
    _: User = Depends(require_roles("teacher", "manager", "admin")),
):
    service = GroupService(db)
    group = await service.get_by_id(group_id)
    service.ensure_teacher_or_higher(current_user.role, group, current_user.id)
    await service.delete(group)