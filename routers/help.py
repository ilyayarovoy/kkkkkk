from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from keyboards.help import menu_help_keyboard

router = Router()

@router.message(Command('help'))
async def help_handler(message: Message):
    username = message.from_user.username or message.from_user.first_name
    await message.answer("Помощь", reply_markup=menu_help_keyboard)