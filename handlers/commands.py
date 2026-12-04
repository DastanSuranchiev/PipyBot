from aiogram import  Router, F 
from aiogram.types import Message, FSInputFile
from aiogram.filters import Command
from handlers import buttons




router_commands = Router()


@router_commands.message(Command('start'))
async def start_header(message: Message):
    await message.answer('Салам алейкум', reply_markup=buttons.main_buttons )


@router_commands.message(Command('mem'))
async def mem_handler(message: Message):
    photo = FSInputFile('media/photo.jpg')
    await message.answer_photo(photo)


from datetime import datetime
@router_commands.message(Command('time'))
async def wtime_handler(message: Message):
    t = datetime.now().strftime("%d.%m.%Y %H:%M")
    await message.answer(f"Сейчас: {t}")


import random
@router_commands.message(Command('random'))
async def random_handler(message: Message):
    n = random.randint(1, 100)
    await message.answer(str(n))