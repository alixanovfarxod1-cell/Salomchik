from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from  aiogram.filters import CommandStart
import asyncio
import funksiyalar


dp = Dispatcher()
TOKEN ="8791333302:AAHYDGndZODeZiC19NJOqnMWdfhGUPkc7RM"
async def main():
    dp.startup.register(funksiyalar.bot_ishga_tushganda)
    dp.message.register(funksiyalar.start_bosganda, CommandStart())
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp.shutdown.register(funksiyalar.bot_ishdan_toxtaganda)
    await dp.start_polling(bot)


asyncio.run(main())