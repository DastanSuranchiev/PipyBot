from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from database.books_db import db


router_fsm_ab = Router()


class AddBook(StatesGroup):
    book_id = State()
    name = State()
    author = State()
    genre = State()


@router_fsm_ab.message(Command('add_book'))
async def start_fsm(message: Message, state: FSMContext):
    await message.answer('Введите номер книги:')
    await state.set_state(AddBook.book_id)


@router_fsm_ab.message(AddBook.book_id)
async def book_id(message: Message, state: FSMContext):
    if not message.text or not message.text.isdecimal():
        await message.answer('Номер книги должен быть числом!')
        return

    await state.update_data(book_id=int(message.text))
    await message.answer('Введите название книги:')
    await state.set_state(AddBook.name)


@router_fsm_ab.message(AddBook.name)
async def name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer('Введите имя автора:')
    await state.set_state(AddBook.author)


@router_fsm_ab.message(AddBook.author)
async def author(message: Message, state: FSMContext):
    await state.update_data(author=message.text)
    await message.answer('Введите жанр книги:')
    await state.set_state(AddBook.genre)


@router_fsm_ab.message(AddBook.genre)
async def genre(message: Message, state: FSMContext):
    await state.update_data(genre=message.text)

    data = await state.get_data()
    print(data)

    await db.add_book_db(
        book_id=data['book_id'],
        name=data['name'],
        author=data['author'],
        genre=data['genre']
    )

    await message.answer(
        f"ДОБАВЛЕНА НОВАЯ КНИГА:\n\n"
        f"Номер книги — {data['book_id']}\n"
        f"Название книги — {data['name']}\n"
        f"Автор — {data['author']}\n"
        f"Жанр — {data['genre']}"
    )

    await state.clear()