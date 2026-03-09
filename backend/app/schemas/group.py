"""Group schemas."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class GroupBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    is_active: bool = True


class GroupCreate(GroupBase):
    teacher_id: int
    center_id: int | None = None


class GroupUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = None
    is_active: Optional[bool] = None
    teacher_id: Optional[int] = None  # Allow updating teacher


class GroupResponse(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    is_active: bool
    teacher_id: int
    center_id: int
    created_at: datetime

    model_config = {"from_attributes": True}


class GroupWithTeacher(GroupResponse):
    teacher_name: Optional[str] = None
    student_count: Optional[int] = 0