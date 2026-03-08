"""Order service - atomic create, status updates, stock/balance handling."""

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.order import Order, OrderItem, OrderStatus
from app.models.wallet import Wallet, WalletTransaction, TransactionType
from app.models.product import Product
from app.repositories.order import OrderRepository
from app.repositories.wallet import WalletRepository
from app.repositories.product import ProductRepository
from app.schemas.order import OrderCreate
from app.utils.exceptions import NotFoundError, BadRequestError, ForbiddenError


class OrderService:
    """Order business logic with atomic operations."""

    def __init__(self, db: AsyncSession):
        self.db = db
        self.repo = OrderRepository(db)
        self.wallet_repo = WalletRepository(db)
        self.product_repo = ProductRepository(db)

    async def create_order(self, user_id: int, data: OrderCreate) -> Order:
        total = 0.0
        items_to_create = []
        products_checked = []

        for oi in data.items:
            product = await self.product_repo.get_by_id(oi.product_id)
            if not product:
                raise BadRequestError(f"Product {oi.product_id} not found")
            if product.stock < oi.quantity:
                raise BadRequestError(
                    f"Insufficient stock for {product.name}. Available: {product.stock}"
                )
            products_checked.append((product, oi.quantity))
            total += product.price * oi.quantity

        wallet = await self.wallet_repo.get_or_create(user_id)
        if wallet.available_balance < total:
            raise BadRequestError(
                f"Insufficient balance. Required: {total}, Available: {wallet.available_balance}"
            )

        wallet.available_balance -= total
        wallet.held_balance += total

        order = Order(user_id=user_id, status=OrderStatus.PENDING, total_amount=total)
        order = await self.repo.create(order, [])

        for product, qty in products_checked:
            product.stock -= qty
            item = OrderItem(
                order_id=order.id,
                product_id=product.id,
                quantity=qty,
                unit_price=product.price,
            )
            items_to_create.append(item)

        await self.repo.create(order, items_to_create)

        tx = WalletTransaction(
            wallet_id=wallet.id,
            type=TransactionType.ORDER_HOLD,
            amount=-total,
            balance_after=wallet.available_balance,
            reference_type="order",
            reference_id=order.id,
            description=f"Order #{order.id} hold",
        )
        await self.wallet_repo.create_transaction(tx)

        return await self.repo.get_by_id(order.id)

    async def get_order(self, order_id: int, user_id: int | None = None, require_owner: bool = False) -> Order:
        order = await self.repo.get_by_id(order_id)
        if not order:
            raise NotFoundError("Order not found")
        if require_owner and user_id and order.user_id != user_id:
            raise ForbiddenError("Not your order")
        return order

    async def approve_order(self, order_id: int) -> Order:
        order = await self.repo.get_by_id(order_id)
        if not order:
            raise NotFoundError("Order not found")
        if order.status != OrderStatus.PENDING:
            raise BadRequestError("Order already processed")
        order.status = OrderStatus.APPROVED
        return await self.repo.update(order)

    async def reject_order(self, order_id: int) -> Order:
        order = await self.repo.get_by_id(order_id)
        if not order:
            raise NotFoundError("Order not found")
        if order.status != OrderStatus.PENDING:
            raise BadRequestError("Order already processed")
        wallet = await self.wallet_repo.get_or_create(order.user_id)
        wallet.available_balance += order.total_amount
        wallet.held_balance -= order.total_amount
        for item in order.items:
            product = await self.product_repo.get_by_id(item.product_id)
            if product:
                product.stock += item.quantity
        order.status = OrderStatus.REJECTED
        tx = WalletTransaction(
            wallet_id=wallet.id,
            type=TransactionType.ORDER_REFUND,
            amount=order.total_amount,
            balance_after=wallet.available_balance,
            reference_type="order",
            reference_id=order.id,
            description=f"Order #{order.id} rejected - refund",
        )
        await self.wallet_repo.create_transaction(tx)
        return await self.repo.update(order)

    async def complete_order(self, order_id: int) -> Order:
        order = await self.repo.get_by_id(order_id)
        if not order:
            raise NotFoundError("Order not found")
        if order.status not in (OrderStatus.PENDING, OrderStatus.APPROVED):
            raise BadRequestError("Order cannot be completed")
        wallet = await self.wallet_repo.get_or_create(order.user_id)
        wallet.held_balance -= order.total_amount
        order.status = OrderStatus.COMPLETED
        tx = WalletTransaction(
            wallet_id=wallet.id,
            type=TransactionType.ORDER_COMPLETE,
            amount=-order.total_amount,
            balance_after=wallet.available_balance + wallet.held_balance,
            reference_type="order",
            reference_id=order.id,
            description=f"Order #{order.id} completed",
        )
        await self.wallet_repo.create_transaction(tx)
        return await self.repo.update(order)

    async def cancel_order(self, order_id: int, user_id: int) -> Order:
        order = await self.repo.get_by_id(order_id)
        if not order:
            raise NotFoundError("Order not found")
        if order.user_id != user_id:
            raise ForbiddenError("Not your order")
        if order.status != OrderStatus.PENDING:
            raise BadRequestError("Order already processed")
        wallet = await self.wallet_repo.get_or_create(order.user_id)
        wallet.available_balance += order.total_amount
        wallet.held_balance -= order.total_amount
        for item in order.items:
            product = await self.product_repo.get_by_id(item.product_id)
            if product:
                product.stock += item.quantity
        order.status = OrderStatus.CANCELLED
        tx = WalletTransaction(
            wallet_id=wallet.id,
            type=TransactionType.ORDER_REFUND,
            amount=order.total_amount,
            balance_after=wallet.available_balance,
            reference_type="order",
            reference_id=order.id,
            description=f"Order #{order.id} cancelled - refund",
        )
        await self.wallet_repo.create_transaction(tx)
        return await self.repo.update(order)
