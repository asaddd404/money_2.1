"""Teacher policy schemas."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class PolicyResponse(BaseModel):
    id: int
    key: str
    value: Optional[str] = None
    description: Optional[str] = None
    created_at: datetime

    model_config = {"from_attributes": True}


class PolicyUpdate(BaseModel):
    value: str = Field(..., min_length=0)
