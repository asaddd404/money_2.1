"""Order routes: create, my orders, detail, approve, reject, complete, cancel."""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies.auth import require_roles, CurrentUser
from app.api.dependencies.db import get_db
from app.models.user import User
from app.schemas.order import OrderCreate, OrderResponse, OrderWithItems, OrderItemResponse
from app.services.order_service import OrderService

router = APIRouter()


@router.post("", response_model=OrderWithItems)
async def create_order(
    data: OrderCreate,
    current_user: CurrentUser,
    db: AsyncSession = Depends(get_db),
    _: User = Depends(require_roles("student")),
):
    service = OrderService(db)
    order = await service.create_order(current_user.id, data)
    return OrderWithItems(
        **OrderResponse.model_validate(order).model_dump(),
        items=[OrderItemResponse.model_validate(i) for i in order.items],
    )


@router.get("", response_model=list[OrderWithItems])
async def my_orders(
    current_user: CurrentUser,
    db: AsyncSession = Depends(get_db),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
):
    from app.repositories.order import OrderRepository
    repo = OrderRepository(db)
    items, _ = await repo.list_by_user(current_user.id, skip=(page - 1) * page_size, limit=page_size)
    return [
        OrderWithItems(
            **OrderResponse.model_validate(o).model_dump(),
            items=[OrderItemResponse.model_validate(i) for i in o.items],
        )
        for o in items
    ]


@router.get("/all", response_model=list[OrderWithItems])
async def list_all_orders(
    current_user: CurrentUser,
    db: AsyncSession = Depends(get_db),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    status: str | None = Query(None),
    _: User = Depends(require_roles("manager", "admin")),
):
    from app.repositories.order import OrderRepository
    repo = OrderRepository(db)
    items, _ = await repo.list_orders(
        skip=(page - 1) * page_size,
        limit=page_size,
        status=status,
    )
    return [
        OrderWithItems(
            **OrderResponse.model_validate(o).model_dump(),
            items=[OrderItemResponse.model_validate(i) for i in o.items],
        )
        for o in items
    ]


@router.get("/{order_id}", response_model=OrderWithItems)
async def get_order(
    order_id: int,
    current_user: CurrentUser,
    db: AsyncSession = Depends(get_db),
):
    service = OrderService(db)
    order = await service.get_order(order_id, user_id=current_user.id, require_owner=(current_user.role == "student"))
    return OrderWithItems(
        **OrderResponse.model_validate(order).model_dump(),
        items=[OrderItemResponse.model_validate(i) for i in order.items],
    )


@router.post("/{order_id}/approve", response_model=OrderResponse)
async def approve_order(
    order_id: int,
    current_user: CurrentUser,
    db: AsyncSession = Depends(get_db),
    _: User = Depends(require_roles("manager", "admin")),
):
    service = OrderService(db)
    order = await service.approve_order(order_id)
    return OrderResponse.model_validate(order)


@router.post("/{order_id}/reject", response_model=OrderResponse)
async def reject_order(
    order_id: int,
    current_user: CurrentUser,
    db: AsyncSession = Depends(get_db),
    _: User = Depends(require_roles("manager", "admin")),
):
    service = OrderService(db)
    order = await service.reject_order(order_id)
    return OrderResponse.model_validate(order)


@router.post("/{order_id}/complete", response_model=OrderResponse)
async def complete_order(
    order_id: int,
    current_user: CurrentUser,
    db: AsyncSession = Depends(get_db),
    _: User = Depends(require_roles("manager", "admin")),
):
    service = OrderService(db)
    order = await service.complete_order(order_id)
    return OrderResponse.model_validate(order)


@router.post("/{order_id}/cancel", response_model=OrderResponse)
async def cancel_order(
    order_id: int,
    current_user: CurrentUser,
    db: AsyncSession = Depends(get_db),
    _: User = Depends(require_roles("student")),
):
    service = OrderService(db)
    order = await service.cancel_order(order_id, current_user.id)
    return OrderResponse.model_validate(order)
