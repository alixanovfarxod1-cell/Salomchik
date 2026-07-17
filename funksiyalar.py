from aiogram.types import Message
from aiogram import Bot



async def bot_ishga_tushganda(bot:Bot):
    await bot.send_message(chat_id=8527986138, text="Bot ishga tushdi...")

async def bot_ishdan_toxtaganda(bot: Bot):
    await bot.send_message(chat_id=8527986138, text="Bot ishdan to'xtadi...")

async def user_malumot(message: Message):
    user_photos = await message.from_user.get_profile_photos()
    xx=f"""
Sizning ma'lumotlaringiz:
Ismingiz: {message.from_user.first_name}
Familiyangiz: {message.from_user.last_name}
Chat ID: {message.from_user.id}
Message Text: {message.text}
Message ID: {message.message_id}
"""

    if user_photos.photos:
        file_id = str(user_photos.photos[0][-1].file_id)
        await message.answer_photo(photo=file_id, caption=xx)
    else:
        await message.answer(text=xx, reply_to_message_id=message.message_id)


async def help_bosganda(message: Message):
    matn = "Bu bot, chuvrqaqlar telegram botni o'rganish uchun xizmat qiladi"
    await message.answer(matn, reply_to_message_id=message.message_id)

async def wikipedia_kitobi_bosganda(message: Message):
    matn ="""Kitob – axborotlarni gʻoya, obraz va bilimlarni saqlash hamda tarqatish, ijtimoiy-siyosiy, ilmiy, estetik qarashlarni shakllantirish vositasi; bilimlar targʻiboti va tarbiya quroli; badiiy, ilmiy asar, ijtimoiy adabiyot. Xalqaro statistikada YUNESKO tavsiyasiga koʻra, hajmi 48 sahifadan kam boʻlmagan, taboqlab tikilgan nodavriy nashrni, shartli ravishda, Kitob. deyish qabul qilingan.
Kitob ishi kitobni yaratish, tayyorlash, uni tarqatish, saqlash, tavsiflash va oʻrganish bilan bogʻliq katta jarayonni oʻz ichiga oladi.
"""
    await message.answer(matn, reply_to_message_id=message.message_id)

async def wikipedia_maktabi_bosganda(message: Message):
    matn ="""Maktab (arabcha: مكتب‎‎) — oʻqituvchi rahbarligida yosh avlodga maʼlumot beriladigan va tarbiyaviy ishlar olib boriladigan oʻquv tarbiya muassasasi. Maktabni quyidagi turlarga boʻlish mumkin:

beriladigan bilimning xarakteriga koʻra – umumiy va professional;
bilimning koʻlamiga koʻra – boshlangʻich (yoki quyi), oʻrta, oliy;
kimning qaramogʻida boʻlishiga qarab – davlat, munitsipal (jamoa) va xususiy;
oʻquvchilar jinsiga koʻra – aralash (har ikki jinsdagi oʻquvchilar uchun), ayollar hamda erlar maktabi;
dinga nisbatan – dunyoviy vadiniy (konfessional);
bolalar maktabda boʻlish vaqtiga qarab – qatnab oʻqi.ма69ор9юб6ydigan maktab.cd86rxc va tunab qolinadigan maktab (pansion, internat va t.k.).
"""
    await message.answer(matn, reply_to_message_id=message.message_id)

async def calculator(message: Message):
    misol = message.text
    try :
        natija =eval(misol)
        await message.answer(f"Natija:{natija} ")
    except:
        await message.answer("Tog'ri misol kiriting")



