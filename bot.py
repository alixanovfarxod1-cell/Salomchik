import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.filters import Command
from deep_translator import GoogleTranslator

TOKEN = "8611070177:AAE8lHANQWaqGz7403nI3XPj1XjDvXmadvU"

bot = Bot(token=TOKEN)
dp = Dispatcher()

user_lang = {}

languages = {
    "🇺🇿 Uzbek": "uz",
    "🇬🇧 English": "en",
    "🇷🇺 Russian": "ru",
    "🇹🇷 Turkish": "tr",
    "🇸🇦 Arabic": "ar",
    "🇨🇳 Chinese": "zh-CN"
}

@dp.message(Command("start"))
async def start_handler(message: types.Message):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=name, callback_data=code)]
            for name, code in languages.items()
        ]
    )
    await message.answer("🌍 Tilni tanlang:", reply_markup=keyboard)

@dp.callback_query()
async def lang_handler(callback: types.CallbackQuery):
    user_lang[callback.from_user.id] = callback.data
    await callback.message.edit_text(f"✅ Tanlangan til: {callback.data}\nEndi matn yuboring.")
    await callback.answer()

@dp.message()
async def translate_handler(message: types.Message):
    user_id = message.from_user.id

    if user_id not in user_lang:
        await message.answer("❗ Avval /start bosib til tanlang")
        return

    try:
        translated = GoogleTranslator(
            source='auto',
            target=user_lang[user_id]
        ).translate(message.text)

        await message.answer(f"🌐 Tarjima:\n{translated}")
    except:
        await message.answer("⚠️ Xatolik yuz berdi")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())