"""Enrollment schemas."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class EnrollmentCreate(BaseModel):
    group_id: int


class EnrollmentResponse(BaseModel):
    id: int
    student_id: int
    group_id: int
    status: str
    created_at: datetime

    model_config = {"from_attributes": True}


class EnrollmentWithDetails(EnrollmentResponse):
    student_name: Optional[str] = None
    group_name: Optional[str] = None


class EnrollmentAction(BaseModel):
    enrollment_id: int
    approved: bool = True
