"""Wallet and transaction schemas."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, computed_field


class WalletResponse(BaseModel):
    id: int
    user_id: int
    available_balance: float
    held_balance: float

    model_config = {"from_attributes": True}

    @computed_field
    @property
    def total_balance(self) -> float:
        return self.available_balance + self.held_balance


class TransactionResponse(BaseModel):
    id: int
    wallet_id: int
    type: str
    amount: float
    balance_after: Optional[float] = None
    description: Optional[str] = None
    reference_type: Optional[str] = None
    reference_id: Optional[int] = None
    created_at: datetime

    model_config = {"from_attributes": True}
