from aiogram import  Router, F 
from aiogram.types import Message, FSInputFile, CallbackQuery
from aiogram.filters import Command
from handlers import buttons
from database.tasks_db import db


router_commands = Router()


@router_commands.message(Command('start'))
async def start_header(message: Message):
    await message.answer('Салам алейкум', reply_markup=buttons.about_keyboard)
    await message.answer(f'Привет. Твой телеграм ID - {message.from_user.id}')


@router_commands.message(Command('mem'))
async def mem_handler(message: Message):
    photo = FSInputFile('media/photo.jpg')
    await message.answer_photo(photo, reply_markup=buttons.main_buttons, 
)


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

@router_commands.message(Command('menu'))
async def all_commands(message: Message):
    await message.answer('/start - здаровается \n'
                         '/mem - отправляет мем с обезъяной\n'
                         '/time - отправляет точную дату и время\n'
                         '/random - выводит рандомное число до 100')

 
@router_commands.message(F.text == 'пока')
async def poka(message: Message):
    await message.answer('До встречи!')




@router_commands.callback_query(F.data == "about")
async def about(callback: CallbackQuery):
    await callback.message.answer(
        "Наше кафе — уютное место, где можно "
        "насладиться вкусным кофе и свежими десертами"
    )
    await callback.answer()


@router_commands.message(Command('tasks'))
async def get_tasks(message: Message):
    tasks = await db.get_task()

    for name, photo, description, deadline, duration, task_id in tasks:
        await message.answer_photo(
            photo=photo,
            caption=(
                f"Название — {name}\n"
                f"Описание — {description}\n"
                f"Дедлайн — {deadline}\n"
                f"Продолжительность — {duration}\n"
                f"ID задачи — {task_id}"
            )
        )