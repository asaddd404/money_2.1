"""Product service."""

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.product import Product
from app.repositories.product import ProductRepository
from app.repositories.center import CenterRepository
from app.schemas.product import ProductCreate, ProductUpdate
from app.utils.exceptions import NotFoundError, BadRequestError


class ProductService:
    """Product (shop) business logic."""

    def __init__(self, db: AsyncSession):
        self.db = db
        self.repo = ProductRepository(db)
        self.center_repo = CenterRepository(db)

    async def create(
        self,
        data: ProductCreate,
        center_id: int | None = None,
    ) -> Product:
        cid = getattr(data, "center_id", None) or center_id
        if not cid:
            center = await self.center_repo.get_first()
            if not center:
                raise BadRequestError("No center configured")
            cid = center.id
        product = Product(
            name=data.name,
            description=data.description,
            price=data.price,
            stock=data.stock,
            image_url=data.image_url,
            center_id=cid,
        )
        return await self.repo.create(product)

    async def get_by_id(self, product_id: int) -> Product:
        product = await self.repo.get_by_id(product_id)
        if not product:
            raise NotFoundError("Product not found")
        return product

    async def update(self, product: Product, data: ProductUpdate) -> Product:
        if data.name is not None:
            product.name = data.name
        if data.description is not None:
            product.description = data.description
        if data.price is not None:
            product.price = data.price
        if data.stock is not None:
            product.stock = data.stock
        if data.image_url is not None:
            product.image_url = data.image_url
        return await self.repo.update(product)

    async def delete(self, product: Product) -> None:
        await self.repo.delete(product)

    async def list_products(
        self,
        *,
        center_id: int | None = None,
        skip: int = 0,
        limit: int = 20,
    ) -> tuple[list[Product], int]:
        return await self.repo.list_products(
            center_id=center_id,
            skip=skip,
            limit=limit,
        )
