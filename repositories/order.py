from sqlalchemy.ext.asyncio import AsyncSession
from models.order import Order


class OrderRepository:

    @staticmethod
    async def create(
            session: AsyncSession,
            user_id: int,
            product_id: int,
            quantity: int,
    ):
        order = Order(
            user_id=user_id,
            product_id=product_id,
            quantity=quantity,
        )
        session.add(order)
        await session.commit()
        return order