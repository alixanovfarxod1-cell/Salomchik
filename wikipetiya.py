from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
import asyncio

from aiogram.types import BotCommand

import funksiyalar
from aiogram.filters import Command, command

dp = Dispatcher()
TOKEN ="8791333302:AAHYDGndZODeZiC19NJOqnMWdfhGUPkc7RM"

async def main():
    dp.startup.register(funksiyalar.bot_ishga_tushganda)
    dp.message.register(funksiyalar.help_bosganda, Command('help'))
    dp.message.register(funksiyalar.user_malumot, Command('user'))
    dp.message.register(funksiyalar.calculator)
    dp.message.register(funksiyalar.wikipedia_kitobi_bosganda, Command('wikipedia_kitobi'))
    dp.message.register(funksiyalar.wikipedia_maktabi_bosganda, Command('wikipedia_maktabi'))
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp.shutdown.register(funksiyalar.bot_ishdan_toxtaganda)
    await bot.set_my_commands(


asyncio.run(main())