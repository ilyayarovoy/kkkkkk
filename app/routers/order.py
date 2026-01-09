from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from app.states.order import OrderState

router = Router()

@router.message(OrderState.waiting_for_product)
async def get_product(message:Message, state: FSMContext):
    await state.update_data(product=message.text)
    await message.answer("Сколько штук вы хотите заказать: ")
    await state.set_state(OrderState.waiting_for_quantity)

@router.message(OrderState.waiting_for_quantity)
async def get_quantity(message:Message, state: FSMContext):
    await state.update_data(quantity=int(message.text))
    data = await state.get_data()
    await message.answer(
        f"Вы заказали:\n"
        f"{data['product']} {data['quantity']} шт.\n"
    )
    await state.clear()



