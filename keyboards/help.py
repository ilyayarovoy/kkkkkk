from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def menu_help_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="Поддержка 24/7",
                callback_data="help:support"
            )
        ],
        [
            InlineKeyboardButton(
                text="Оставить отзыв",
                callback_data="help:review"
            )
        ]
    ])