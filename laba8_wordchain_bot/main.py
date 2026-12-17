import asyncio

from aiogram import Bot, Dispatcher

from config import BOT_TOKEN
from routers.start import router as start_router
from routers.game import router as game_router


async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    dp.include_router(start_router)  # роутер старту та допомоги
    dp.include_router(game_router)  # роутер самої гри

    print("Бота запущено!")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
