from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.types import BotCommand
from aiogram.filters import Command
import fun

dp =Dispatcher()
TOKEN ="8791333302:AAHYDGndZODeZiC19NJOqnMWdfhGUPkc7RM"
dp.startup.register(fun.qanday_odam )
dp.message.register(fun.help_bosganda, Command('help'))
bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
BotCommand (command='help', description='Bu bot, chuvrqaqlar telegram botni organish uchun xizmat qiladi')]
    )

