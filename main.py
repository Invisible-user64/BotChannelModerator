import asyncio
from aiogram import Dispatcher, Bot
from dotenv import load_dotenv
import os

load_dotenv()

bot = Bot(token=os.getenv("TOKEN"))
dp = Dispatcher()

async def main():
    dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())