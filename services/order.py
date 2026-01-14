from db.session import SessionLocal
from repositories.order import OrderRepository

class OrderService:

    @staticmethod
    async def create_order(
            user_id: int,
            product_id: int,
            quantity: int,
    ):
        if quantity <= 0:
            raise ValueError('Количество должно быть больше 0')
        async with SessionLocal() as session:
            return await OrderRepository.create(
                session=session,
                user_id=user_id,
                product_id=product_id,
                quantity=quantity,
            )