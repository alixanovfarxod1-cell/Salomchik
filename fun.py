from aiogram.filters import CommandObject
from aiogram.types import Message
from aiogram import Bot




async def qanday_son(message: Message):
   pass

async def help_bosganda(message: Message):
    matn = "Bu bot, chuvrqaqlar telegram botni o'rganish uchun xizmat qiladi"
    await message.answer(matn, reply_to_message_id=message.message_id)



async def qanday_odam(message: Message):
    try:
        query1 = message.text.replace('/qanday_odam', '').strip()
        son = int(query1)
        if son > 18:
            await message.answer('Siz katta odam')
        else:
            await message.answer('siz hali voyaga yetmagansiz')
    except:
        await message.answer("Son kiritng.")




























