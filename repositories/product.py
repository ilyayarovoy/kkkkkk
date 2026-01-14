from sqlalchemy.ext.asyncio import AsyncSession
from models.products import Product



class ProductRepository:

    @staticmethod
    async def create(
        session: AsyncSession,
        name: str,
        price: int,
        stock: int
    ) -> Product:
        product = Product(
            name=name,
            price=price,
            stock=stock
        )
        session.add(product)
        await session.flush()
        return product

    @staticmethod
    async def get_all(session: AsyncSession):
        result = await session.execute(
            Product.__table__.select()
        )
        return result.all()