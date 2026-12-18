from aiogram import Bot, types, Router,F
from aiogram.filters import Command
import requests


router = Router()
@router.message(Command("start"))
async def start_message(message: types.Message,bot:Bot):


    assert message.from_user is not None
    about = (f"Assalomu alaykum {message.from_user.full_name}\nBizning nomoz vaqtlarini aniqlaydigan botimizga hush kelibsiz")
    city_name = "qaysi hudud nomoz vaqtlarini bilmoqchisiz"
    await message.answer(about)
    await message.answer(city_name)


@router.message(F.text)
async def namaz_time(message:types.Message):
    url = f"https://api.aladhan.com/v1/timingsByCity?city={message.text}&country=Uzbekistan&method=2"
    url_res = requests.get(url)
    data = url_res.json()
    print(message)
    timings = data["data"]["timings"]
    assert message.text is not None
    ext = f"""
    Shahar: {message.text.title()}
    Bomdod: {timings['Fajr']}
    Quyosh: {timings['Sunrise']}
    Peshin: {timings['Dhuhr']}
    Asr: {timings['Asr']}
    Shom: {timings['Maghrib']}
    Xufton: {timings['Isha']}
    """


    await message.answer(ext)