import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart

TOKEN = "8791333302:AAHYDGndZODeZiC19NJOqnMWdfhGUPkc7RM"

bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: types.Message):
    await message.answer("Salom!")


@dp.message()
async def qaytarish(message: types.Message):
    await message.answer(message.text)

async def main():
    print("Bot ishlayapti...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())