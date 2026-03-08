"""Order schemas."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class OrderItemCreate(BaseModel):
    product_id: int = Field(..., gt=0)
    quantity: int = Field(..., gt=0, le=100)


class OrderCreate(BaseModel):
    items: list[OrderItemCreate] = Field(..., min_length=1)


class OrderItemResponse(BaseModel):
    id: int
    order_id: int
    product_id: int
    quantity: int
    unit_price: float

    model_config = {"from_attributes": True}


class OrderResponse(BaseModel):
    id: int
    user_id: int
    status: str
    total_amount: float
    created_at: datetime

    model_config = {"from_attributes": True}


class OrderWithItems(OrderResponse):
    items: list[OrderItemResponse] = []


class OrderStatusUpdate(BaseModel):
    status: str = Field(..., pattern="^(approved|rejected|completed|cancelled)$")
