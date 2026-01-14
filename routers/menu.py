from aiogram import Router
from aiogram.types import CallbackQuery

from aiogram.fsm.context import FSMContext
from states.order import OrderState

from keyboards.help import menu_help_keyboard

router = Router()


@router.callback_query(lambda query: query.data == 'menu:order')
async def menu_order(callback: CallbackQuery, state: FSMContext):
    await callback.message.answer("Введите название ножа")
    await state.set_state(OrderState.product)
    await callback.answer()

@router.callback_query(lambda query: query.data == 'menu:help')
async def menu_help(callback: CallbackQuery):
    await callback.message.answer("Выберите действие", reply_markup=menu_help_keyboard())
    await callback.answer()