from aiogram import Router
from aiogram.types import CallbackQuery

from aiogram.fsm.context import FSMContext
from app.states.order import OrderState

router = Router()

@router.callback_query(lambda c: c.data == "menu:order")
async def menu_order(callback: CallbackQuery, state: FSMContext):
    await callback.message.answer("Введите название ножа:")  # старт диалога
    await state.set_state(OrderState.waiting_for_product)
    await callback.answer()


@router.callback_query(lambda c: c.data == "menu:help")
async def menu_help(callback: CallbackQuery):
    await callback.message.answer("📃 Справка")
    await callback.answer()