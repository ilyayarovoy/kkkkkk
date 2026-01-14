from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command
from services.product import ProductService

router = Router()


@router.message(Command("catalog"))
async def catalog(message: Message):
    products = await ProductService.get_products()

    if not products:
        await message.answer("Каталог пуст")
        return

    text = "🛒 Каталог:\n\n"
    for product in products:
        text += f"{product.name} — {product.price} ₽ (в наличии {product.stock})\n"

    await message.answer(text)