import asyncio
from aiogram import Bot, Dispatcher

from routers import start, help, menu, order, help_menu, admin, catalog

from config import get_token
TOKEN = get_token()


async def main():

    bot = Bot(token=TOKEN)
    dp = Dispatcher()

    dp.include_router(start.router)
    dp.include_router(help.router)
    dp.include_router(menu.router)
    dp.include_router(order.router)
    dp.include_router(help_menu.router)
    dp.include_router(admin.router)
    dp.include_router(catalog.router)

    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())




