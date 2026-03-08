"""Group service."""

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.group import Group
from app.repositories.group import GroupRepository
from app.repositories.center import CenterRepository
from app.schemas.group import GroupCreate, GroupUpdate
from app.utils.exceptions import NotFoundError, ForbiddenError, BadRequestError


class GroupService:
    """Group business logic."""

    def __init__(self, db: AsyncSession):
        self.db = db
        self.repo = GroupRepository(db)
        self.center_repo = CenterRepository(db)

    async def create(
        self,
        data: GroupCreate,
        teacher_id: int,
        center_id: int | None = None,
    ) -> Group:
        cid = data.center_id if hasattr(data, "center_id") else center_id
        if not cid:
            center = await self.center_repo.get_first()
            if not center:
                raise BadRequestError("No center configured")
            cid = center.id
        group = Group(
            name=data.name,
            description=data.description,
            is_active=data.is_active,
            teacher_id=teacher_id,
            center_id=cid,
        )
        return await self.repo.create(group)

    async def get_by_id(self, group_id: int) -> Group:
        group = await self.repo.get_by_id(group_id)
        if not group:
            raise NotFoundError("Group not found")
        return group

    async def update(self, group: Group, data: GroupUpdate) -> Group:
        if data.name is not None:
            group.name = data.name
        if data.description is not None:
            group.description = data.description
        if data.is_active is not None:
            group.is_active = data.is_active
        return await self.repo.update(group)

    async def delete(self, group: Group) -> None:
        await self.repo.delete(group)

    async def list_groups(
        self,
        *,
        teacher_id: int | None = None,
        center_id: int | None = None,
        skip: int = 0,
        limit: int = 20,
    ) -> tuple[list[Group], int]:
        return await self.repo.list_groups(
            teacher_id=teacher_id,
            center_id=center_id,
            skip=skip,
            limit=limit,
        )

    def ensure_teacher_or_higher(self, user_role: str, group: Group, user_id: int) -> None:
        if user_role == "admin" or user_role == "manager":
            return
        if user_role == "teacher" and group.teacher_id == user_id:
            return
        raise ForbiddenError("Not allowed to modify this group")
