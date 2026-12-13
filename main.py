import os
import sys
import asyncio
import logging

from dotenv import load_dotenv

load_dotenv()

from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

import database as db
from handlers import router


async def main():
    token = os.getenv("BOT_TOKEN")
    if not token or not os.getenv("ADMIN_ID"):
        sys.exit("Error: BOT_TOKEN or ADMIN_ID environment variable not set.")

    db.init_db()
    bot = Bot(token=token)
    dp = Dispatcher(storage=MemoryStorage())
    dp.include_router(router)

    print("Бот запущен!")
    try:
        await dp.start_polling(bot)
    finally:
        print("Бот завершил работу!")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
