from aiogram import Bot, Dispatcher, types
from asyncio import run
from function import start_message,namaz_time
from function import router


dp = Dispatcher()
bot = Bot("8724465762:AAG8Z70JkhySFbGVbl3u8i-9mM_wHLjc0VY")


async def start():
    dp.include_router(router)
    await dp.start_polling(bot)


run(start())