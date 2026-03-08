"""Wallet repository."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.wallet import Wallet, WalletTransaction


class WalletRepository:
    """Wallet data access."""

    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_user_id(self, user_id: int) -> Wallet | None:
        result = await self.db.execute(
            select(Wallet).where(Wallet.user_id == user_id)
        )
        return result.scalar_one_or_none()

    async def get_or_create(self, user_id: int) -> Wallet:
        wallet = await self.get_by_user_id(user_id)
        if wallet:
            return wallet
        wallet = Wallet(user_id=user_id)
        self.db.add(wallet)
        await self.db.flush()
        await self.db.refresh(wallet)
        return wallet

    async def create_transaction(self, tx: WalletTransaction) -> WalletTransaction:
        self.db.add(tx)
        await self.db.flush()
        await self.db.refresh(tx)
        return tx

    async def list_transactions(
        self,
        wallet_id: int,
        *,
        skip: int = 0,
        limit: int = 50,
    ) -> tuple[list[WalletTransaction], int]:
        from sqlalchemy import func

        count_q = select(func.count(WalletTransaction.id)).where(
            WalletTransaction.wallet_id == wallet_id
        )
        total = (await self.db.execute(count_q)).scalar() or 0
        result = await self.db.execute(
            select(WalletTransaction)
            .where(WalletTransaction.wallet_id == wallet_id)
            .order_by(WalletTransaction.created_at.desc())
            .offset(skip)
            .limit(limit)
        )
        return list(result.scalars().all()), total
