"""Award (coin) service."""

from datetime import date, datetime, timezone

from sqlalchemy import select, and_
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.wallet import Wallet, WalletTransaction, TransactionType
from app.models.enrollment import Enrollment, EnrollmentStatus
from app.repositories.wallet import WalletRepository
from app.repositories.enrollment import EnrollmentRepository
from app.repositories.group import GroupRepository
from app.repositories.policy import PolicyRepository
from app.schemas.award import AwardCreate
from app.utils.exceptions import NotFoundError, ForbiddenError, BadRequestError


class AwardService:
    """Award coins to students - teacher only to own students."""

    def __init__(self, db: AsyncSession):
        self.db = db
        self.wallet_repo = WalletRepository(db)
        self.enrollment_repo = EnrollmentRepository(db)
        self.group_repo = GroupRepository(db)
        self.policy_repo = PolicyRepository(db)

    async def award_coins(
        self,
        teacher_id: int,
        data: AwardCreate,
    ) -> WalletTransaction:
        enrollment = None
        for e in await self.enrollment_repo.list_by_student(data.student_id):
            if e.status == EnrollmentStatus.APPROVED:
                group = await self.group_repo.get_by_id(e.group_id)
                if group and group.teacher_id == teacher_id:
                    enrollment = e
                    break
        if not enrollment:
            raise ForbiddenError("Student is not in your group")

        policy = await self.policy_repo.get_or_create(
            "teacher_daily_same_reason_limit",
            default_value="1",
            description="Max awards per student per reason per day",
        )
        limit = int(policy.value or "1")
        from app.models.wallet import WalletTransaction
        if limit > 0:
            today_start = datetime.combine(date.today(), datetime.min.time()).replace(tzinfo=timezone.utc)
            from sqlalchemy import func
            check = await self.db.execute(
                select(WalletTransaction)
                .join(Wallet)
                .where(
                    Wallet.user_id == data.student_id,
                    WalletTransaction.type == TransactionType.AWARD,
                    WalletTransaction.description == data.reason,
                    WalletTransaction.created_at >= today_start,
                )
            )
            existing = check.scalars().all()
            if len(existing) >= limit:
                raise BadRequestError(
                    "Daily limit reached for awarding this student with same reason"
                )

        wallet = await self.wallet_repo.get_or_create(data.student_id)
        new_balance = wallet.available_balance + data.amount
        wallet.available_balance = new_balance

        tx = WalletTransaction(
            wallet_id=wallet.id,
            type=TransactionType.AWARD,
            amount=data.amount,
            balance_after=new_balance,
            reference_type="award",
            reference_id=None,
            description=data.reason,
        )
        return await self.wallet_repo.create_transaction(tx)
