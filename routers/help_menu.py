from aiogram import Router
from aiogram.types import CallbackQuery, Message

from aiogram.fsm.context import FSMContext
from states.support import SupportState
from states.review import ReviewState

from services.support import SupportService

router = Router()


@router.callback_query(lambda query: query.data == 'help:support')
async def help_support(callback: CallbackQuery, state: FSMContext):
    await callback.message.answer("Опишите вашу проблему")
    await state.set_state(SupportState.response_from_user)
    await callback.answer()

@router.message(SupportState.response_from_user)
async def get_response(message: Message, state: FSMContext):
    await state.update_data(response=message.text)
    await message.answer("Спасибо за запрос. Сейчас вам ответит администратор")
    data = await state.get_data()

    try:
       await SupportService.create_support(
           support_text=data['response'],
       )
    except ValueError as e:
        await message.answer(str(e))
    await state.clear()



@router.callback_query(lambda query: query.data == 'help:review')
async def help_review(callback: CallbackQuery):
    await callback.message.answer("Напишите ваш отзыв")
    await callback.answer()

@router.message(ReviewState.review_from_user)
async def get_review(message: Message, state: FSMContext):
    await state.update_data(review=message.text)
    await message.answer("Спасибо за отзыв!")
    data = await state.get_data()
    print(data)
    await state.clear()

