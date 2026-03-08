"""Award schemas."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class AwardCreate(BaseModel):
    student_id: int = Field(..., gt=0)
    amount: float = Field(..., gt=0, le=10000)
    reason: str = Field(..., min_length=1, max_length=500)


class AwardResponse(BaseModel):
    id: int
    wallet_id: int
    amount: float
    type: str
    description: Optional[str] = None
    reference_type: Optional[str] = None
    reference_id: Optional[int] = None
    created_at: datetime

    model_config = {"from_attributes": True}
