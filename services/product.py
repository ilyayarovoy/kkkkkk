from db.session import SessionLocal
from repositories.product import ProductRepository


class ProductService:

    @staticmethod
    async def add_product(name: str, price: int, stock: int):
        if price <= 0:
            raise ValueError("Цена должна быть больше 0")
        if stock < 0:
            raise ValueError("Количество не может быть отрицательным")

        async with SessionLocal() as session:
            product = await ProductRepository.create(
                session=session,
                name=name,
                price=price,
                stock=stock
            )
            await session.commit()
            return product

    @staticmethod
    async def get_products():
        async with SessionLocal() as session:
            return await ProductRepository.get_all(session)