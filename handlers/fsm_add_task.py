from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from database import db

router_fsm = Router()

class AddTask(StatesGroup):
    task_name = State()
    description = State()
    deadline = State()
    task_fon = State()


@router_fsm.message(Command('add_task'))
async def start_fsm(message: Message, state: FSMContext):
    await message.answer("Введите название задачи:")
    await state.set_state(AddTask.task_name) 



@router_fsm.message(AddTask.task_name)
async def add_task_name(message: Message, state: FSMContext):
    await state.update_data(task_name=message.text)
    await message.answer('Введите описание товару')
    await state.set_state(AddTask.description)

@router_fsm.message(AddTask.description)
async def add_description(message: Message, state: FSMContext):
    await state.update_data(description=message.text)
    await message.answer('Введите дедлайн')
    await state.set_state(AddTask.deadline)

@router_fsm.message(AddTask.deadline)
async def add_deadline(message: Message, state: FSMContext):
    await state.update_data(deadline=message.text)
    await message.answer('Добавьте фон для задачи')
    await state.set_state(AddTask.task_fon)


@router_fsm.message(AddTask.task_fon, F.photo)
async def add_task_fon(message: Message, state: FSMContext):
    await state.update_data(task_fon=message.photo[-1].file_id)

    data = await state.get_data()

    print(f"ID фото - {data['task_fon']}")

    await message.answer_photo(
        photo=data['task_fon'],
        caption=(
            f"Название задачи — {data['task_name']}\n"
            f"Описание задачи — {data['description']}\n"
            f"Дедлайн — {data['deadline']}"
        )
    )

    await state.clear()




class AddDrink(StatesGroup):
    name = State()
    description = State()
    price = State()
    photo = State()


@router_fsm.message(Command("add_drink"))
async def start_fsm(message: Message, state: FSMContext):
    await message.answer("Введите название напитка:")
    await state.set_state(AddDrink.name)


@router_fsm.message(AddDrink.name)
async def add_name(message: Message, state: FSMContext):

    if message.text is None:
        await message.answer("Введите название напитка текстом!")
        return

    await state.update_data(name=message.text)
    await message.answer("Введите цену напитка:")
    await state.set_state(AddDrink.price)


@router_fsm.message(AddDrink.price)
async def add_price(message: Message, state: FSMContext):

    if not message.text or not message.text.isdecimal():
        await message.answer("Введите цену целым числом!")
        return

    if int(message.text) <= 0:
        await message.answer("Цена должна быть больше нуля!")
        return

    await state.update_data(price=int(message.text))
    await message.answer("Введите описание напитка:")
    await state.set_state(AddDrink.description)


@router_fsm.message(AddDrink.description)
async def add_description(message: Message, state: FSMContext):

    if message.text is None:
        await message.answer(" Введите описание текстом!")
        return

    await state.update_data(description=message.text)
    await message.answer("Отправьте фото напитка:")
    await state.set_state(AddDrink.photo)


@router_fsm.message(AddDrink.photo)
async def add_photo(message: Message, state: FSMContext):

    if not message.photo:
        await message.answer("тправьте именно фотографию!")
        return

    await state.update_data(photo=message.photo[-1].file_id)

    data = await state.get_data()

    print(f"ID фото - {data['photo']}")

    await message.answer_photo(
        photo=data["photo"],
        caption=f"Название — {data['name']}\n"
                f"Цена — {data['price']} сом\n"
                f"Описание — {data['description']}"
    )
    await db.add_drinks_db(name=data['name'], price=data['price'], description=data['description'], photo=data['photo'])
    await state.clear()