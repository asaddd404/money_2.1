"""Product routes: create, list, detail, update, delete."""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies.auth import get_current_user, require_roles, CurrentUser
from app.api.dependencies.db import get_db
from app.schemas.product import ProductCreate, ProductUpdate, ProductResponse
from app.schemas.common import PaginatedResponse
from app.services.product_service import ProductService

router = APIRouter()


@router.post("", response_model=ProductResponse)
async def create_product(
    data: ProductCreate,
    current_user: CurrentUser = Depends(require_roles("manager", "admin")),
    db: AsyncSession = Depends(get_db),
):
    service = ProductService(db)
    center_id = getattr(data, "center_id", None) or current_user.center_id
    product = await service.create(data, center_id=center_id)
    return ProductResponse.model_validate(product)


@router.get("", response_model=PaginatedResponse[ProductResponse])
async def list_products(
    current_user: CurrentUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
):
    service = ProductService(db)
    center_id = current_user.center_id if current_user.role != "admin" else None
    items, total = await service.list_products(
        center_id=center_id,
        skip=(page - 1) * page_size,
        limit=page_size,
    )
    return PaginatedResponse(
        items=[ProductResponse.model_validate(p) for p in items],
        total=total,
        page=page,
        page_size=page_size,
    )


@router.get("/{product_id}", response_model=ProductResponse)
async def get_product(
    product_id: int,
    current_user: CurrentUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    service = ProductService(db)
    product = await service.get_by_id(product_id)
    return ProductResponse.model_validate(product)


@router.patch("/{product_id}", response_model=ProductResponse)
async def update_product(
    product_id: int,
    data: ProductUpdate,
    current_user: CurrentUser = Depends(require_roles("manager", "admin")),
    db: AsyncSession = Depends(get_db),
):
    service = ProductService(db)
    product = await service.get_by_id(product_id)
    return await service.update(product, data)


@router.delete("/{product_id}", status_code=204)
async def delete_product(
    product_id: int,
    current_user: CurrentUser = Depends(require_roles("manager", "admin")),
    db: AsyncSession = Depends(get_db),
):
    service = ProductService(db)
    product = await service.get_by_id(product_id)
    await service.delete(product)
