from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def main_menu_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="Заказать",
                callback_data="menu:order"
            )
        ],
        [
            InlineKeyboardButton(
                text="Помощь",
                callback_data="menu:help"
            )
        ]
    ])