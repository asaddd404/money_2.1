"""User schemas."""

from datetime import datetime
from typing import Optional, Literal

from pydantic import BaseModel, EmailStr, Field


class UserBase(BaseModel):
    full_name: str = Field(..., min_length=1, max_length=255)
    avatar_url: Optional[str] = None
    bio: Optional[str] = None


class UserCreate(UserBase):
    """Public registration — role is always forced to 'student'."""
    email: EmailStr
    password: str = Field(..., min_length=8, max_length=100)
    group_id: Optional[int] = None  # Optional: student can pick a group on register


class UserCreateByAdmin(UserBase):
    """Used by manager/admin to create teacher, manager, or admin accounts."""
    email: EmailStr
    password: str = Field(..., min_length=8, max_length=100)
    role: Literal["teacher", "manager", "admin"] = "teacher"


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserUpdate(UserBase):
    full_name: Optional[str] = Field(None, min_length=1, max_length=255)
    avatar_url: Optional[str] = None
    bio: Optional[str] = None


class UserResponse(BaseModel):
    id: int
    email: str
    full_name: str
    role: str
    is_active: bool
    avatar_url: Optional[str] = None
    bio: Optional[str] = None
    center_id: Optional[int] = None
    created_at: datetime

    model_config = {"from_attributes": True}


class UserPublic(BaseModel):
    id: int
    full_name: str
    avatar_url: Optional[str] = None

    model_config = {"from_attributes": True}