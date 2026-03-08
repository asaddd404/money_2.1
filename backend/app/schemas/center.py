"""Center schemas."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class CenterBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    slug: str = Field(..., min_length=1, max_length=100)


class CenterCreate(CenterBase):
    pass


class CenterResponse(BaseModel):
    id: int
    name: str
    slug: str
    created_at: datetime

    model_config = {"from_attributes": True}
