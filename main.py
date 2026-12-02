from aiogram import Bot, Dispatcher, Router, F 
from aiogram.types import Message, FSInputFile
from aiogram.filters import Command
import asyncio
import logging
from decouple import config


TOKEN = config("BOT_TOKEN")
bot = Bot(token = TOKEN)
print(TOKEN)
router = Router()


@router.message(Command('start'))
async def start_header(message: Message):
    await message.answer('Салам алейкум')


@router.message(Command('mem'))
async def mem_handler(message: Message):
    photo = FSInputFile('media/photo.jpg')
    await message.answer_photo(photo)


from datetime import datetime
@router.message(Command('time'))
async def wtime_handler(message: Message):
    t = datetime.now().strftime("%d.%m.%Y %H:%M")
    await message.answer(f"Сейчас: {t}")


import random
@router.message(Command('random'))
async def random_handler(message: Message):
    n = random.randint(1, 100)
    await message.answer(str(n))



async def main():
    dp = Dispatcher()
    dp.include_router(router=router)
    await dp.start_polling(bot)

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())