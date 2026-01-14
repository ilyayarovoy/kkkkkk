from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from config import get_admin_id
from services.product import ProductService

admin_id = get_admin_id()

router = Router()

@router.message(Command('add_product'))
async def add_product(message: Message):
    if admin_id != str(message.from_user.id):
        await message.answer("❌ Доступ запрещен")
        return


    try:
        _, name, price, stock = message.text.split()
        product = await ProductService.add_product(
            name=name,
            price=int(price),
            stock=int(stock)
        )
        await message.answer(f"✅ Товар добавлен: {product.name}")
    except Exception as e:
        await message.answer(e)
        raise

