import asyncio
import os
from dotenv import load_dotenv


from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message

import logging

load_dotenv()

bot = Bot(token=os.getenv("BOT_TOKEN"))
dp = Dispatcher()


@dp.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer("Привет!")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        logging.basicConfig(level=logging.INFO)
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот остановлен")