"""Authentication service."""

import hashlib
from datetime import datetime, timedelta, timezone

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import get_settings
from app.core.security import (
    get_password_hash,
    verify_password,
    create_access_token,
    create_refresh_token,
    decode_token,
)
from app.models.user import User
from app.models.refresh_token import RefreshToken
from app.repositories.user import UserRepository
from app.repositories.refresh_token import RefreshTokenRepository
from app.schemas.auth import TokenPair
from app.schemas.user import UserCreate, UserCreateByAdmin
from app.utils.exceptions import UnauthorizedError, ConflictError


def _hash_token(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()


def _rt_expires_at() -> datetime:
    settings = get_settings()
    return datetime.now(timezone.utc) + timedelta(days=settings.refresh_token_expire_days)


class AuthService:
    """Authentication business logic."""

    def __init__(self, db: AsyncSession):
        self.db = db
        self.user_repo = UserRepository(db)
        self.rt_repo = RefreshTokenRepository(db)

    async def register(self, data: UserCreate) -> tuple[User, TokenPair]:
        """Public registration — role is ALWAYS forced to student."""
        existing = await self.user_repo.get_by_email(data.email)
        if existing:
            raise ConflictError("Email already registered")

        user = User(
            email=data.email,
            hashed_password=get_password_hash(data.password),
            full_name=data.full_name,
            role="student",  # HARDCODED — cannot be overridden
            avatar_url=data.avatar_url,
            bio=data.bio,
        )
        user = await self.user_repo.create(user)

        # If student picked a group — auto-create pending enrollment
        if data.group_id:
            from app.models.enrollment import Enrollment
            from app.repositories.enrollment import EnrollmentRepository
            enrollment_repo = EnrollmentRepository(self.db)
            enrollment = Enrollment(
                student_id=user.id,
                group_id=data.group_id,
                status="pending",
            )
            await enrollment_repo.create(enrollment)

        token_pair = self._create_tokens(user)
        rt = RefreshToken(
            user_id=user.id,
            token_hash=_hash_token(token_pair.refresh_token),
            expires_at=_rt_expires_at(),
        )
        await self.rt_repo.create(rt)
        return user, token_pair

    async def register_by_admin(self, data: UserCreateByAdmin) -> User:
        """Admin/manager creates teacher, manager, or admin account."""
        existing = await self.user_repo.get_by_email(data.email)
        if existing:
            raise ConflictError("Email already registered")

        user = User(
            email=data.email,
            hashed_password=get_password_hash(data.password),
            full_name=data.full_name,
            role=data.role,  # role allowed here — only manager/admin can call this
            avatar_url=data.avatar_url,
            bio=data.bio,
        )
        return await self.user_repo.create(user)

    def _create_tokens(self, user: User) -> TokenPair:
        access = create_access_token(
            user.id,
            extra_claims={"role": user.role, "email": user.email},
        )
        refresh = create_refresh_token(user.id)
        return TokenPair(access_token=access, refresh_token=refresh)

    async def login(self, email: str, password: str) -> TokenPair:
        user = await self.user_repo.get_by_email(email)
        if not user or not verify_password(password, user.hashed_password):
            raise UnauthorizedError("Invalid email or password")
        if not user.is_active:
            raise UnauthorizedError("Account is deactivated")
        token_pair = self._create_tokens(user)
        rt = RefreshToken(
            user_id=user.id,
            token_hash=_hash_token(token_pair.refresh_token),
            expires_at=_rt_expires_at(),
        )
        await self.rt_repo.create(rt)
        return token_pair

    async def refresh(self, refresh_token: str) -> TokenPair:
        payload = decode_token(refresh_token)
        if not payload or payload.get("type") != "refresh":
            raise UnauthorizedError("Invalid refresh token")
        token_hash = _hash_token(refresh_token)
        stored = await self.rt_repo.get_by_hash(token_hash)
        if not stored:
            raise UnauthorizedError("Refresh token expired or revoked")
        user = await self.user_repo.get_by_id(int(payload["sub"]))
        if not user or not user.is_active:
            raise UnauthorizedError("User not found or inactive")
        token_pair = self._create_tokens(user)
        await self.rt_repo.revoke_by_hash(token_hash)
        rt = RefreshToken(
            user_id=user.id,
            token_hash=_hash_token(token_pair.refresh_token),
            expires_at=_rt_expires_at(),
        )
        await self.rt_repo.create(rt)
        return token_pair

    async def logout(self, refresh_token: str) -> None:
        token_hash = _hash_token(refresh_token)
        await self.rt_repo.revoke_by_hash(token_hash)
