"""Wallet service."""

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.wallet import Wallet
from app.repositories.wallet import WalletRepository
from app.utils.exceptions import NotFoundError


class WalletService:
    """Wallet business logic."""

    def __init__(self, db: AsyncSession):
        self.db = db
        self.repo = WalletRepository(db)

    async def get_or_create_wallet(self, user_id: int) -> Wallet:
        return await self.repo.get_or_create(user_id)

    async def get_transactions(
        self,
        user_id: int,
        *,
        skip: int = 0,
        limit: int = 50,
    ) -> tuple[list, int]:
        wallet = await self.repo.get_or_create(user_id)
        return await self.repo.list_transactions(wallet.id, skip=skip, limit=limit)
