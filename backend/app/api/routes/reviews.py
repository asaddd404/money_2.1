"""Review routes: create, list."""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies.auth import get_current_user, require_roles, CurrentUser
from app.api.dependencies.db import get_db
from app.schemas.review import ReviewCreate, ReviewResponse, ReviewWithUser
from app.schemas.common import PaginatedResponse
from app.services.review_service import ReviewService

router = APIRouter()


@router.post("", response_model=ReviewResponse)
async def create_review(
    data: ReviewCreate,
    current_user: CurrentUser = Depends(require_roles("student")),
    db: AsyncSession = Depends(get_db),
):
    service = ReviewService(db)
    review = await service.create(current_user.id, data)
    return ReviewResponse.model_validate(review)


@router.get("", response_model=list[ReviewWithUser])
async def list_recent_reviews(
    current_user: CurrentUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
    limit: int = Query(10, le=50),
):
    service = ReviewService(db)
    items = await service.list_recent(limit=limit)
    return [
        ReviewWithUser(
            **ReviewResponse.model_validate(r).model_dump(),
            user_name=r.user.full_name if r.user else None,
        )
        for r in items
    ]


@router.get("/product/{product_id}", response_model=PaginatedResponse[ReviewWithUser])
async def list_reviews_by_product(
    product_id: int,
    current_user: CurrentUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
):
    service = ReviewService(db)
    items, total = await service.list_by_product(
        product_id,
        skip=(page - 1) * page_size,
        limit=page_size,
    )
    return PaginatedResponse(
        items=[
            ReviewWithUser(
                **ReviewResponse.model_validate(r).model_dump(),
                user_name=r.user.full_name if r.user else None,
            )
            for r in items
        ],
        total=total,
        page=page,
        page_size=page_size,
    )
