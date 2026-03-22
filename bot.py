import asyncio
import logging

from aiogram import Bot, Dispatcher

from config import API_TOKEN
from database import create_table

from handlers import start, quiz, answers, stats

logging.basicConfig(level=logging.INFO)

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

dp.include_router(start.router)
dp.include_router(quiz.router)
dp.include_router(answers.router)
dp.include_router(stats.router)


async def main():
    await create_table()
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())