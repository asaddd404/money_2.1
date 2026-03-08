"""Leaderboard schemas."""

from pydantic import BaseModel
from typing import Optional


class LeaderboardEntry(BaseModel):
    rank: int
    user_id: int
    full_name: str
    total_coins: float
    avatar_url: Optional[str] = None


class LeaderboardResponse(BaseModel):
    period: str
    entries: list[LeaderboardEntry]
