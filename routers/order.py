from aiogram import Router
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from states.order import OrderState

from services.order import OrderService

router = Router()

@router.message(OrderState.product)
async def get_product(message: Message, state: FSMContext):
    await state.update_data(product=message.text)
    await message.answer("Введите кол-во")
    await state.set_state(OrderState.quantity)

@router.message(OrderState.quantity)
async def get_quantity(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("Введите цифрами")
        return
    await state.update_data(quantity=message.text)
    data = await state.get_data()

    try:
        await OrderService.create_order(
            user_id=message.from_user.id,
            product_id=data['product'],
            quantity=int(message.text))

        await message.answer(f"Вы заказали:\n"
            f"{data['product']} {data['quantity']} шт.")

        await state.clear()

    except ValueError as e:
        await message.answer(str(e))
