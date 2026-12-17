import asyncio

from aiogram import Bot, Dispatcher

from config import BOT_TOKEN

from routers import start, game, help


async def main():

    bot = Bot(token=BOT_TOKEN)

    dp = Dispatcher()

    dp.include_router(start.router)
    dp.include_router(game.router)
    dp.include_router(help.router)

    print("Бот Правда чи дія успішно запущений!")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())