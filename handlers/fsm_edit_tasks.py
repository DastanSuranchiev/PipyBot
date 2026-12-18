from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from handlers import buttons
from database.tasks_db import db


class EditTasks(StatesGroup):
    field = State()
    new_value = State()


router_fsm_edit = Router()

@router_fsm_edit.callback_query(F.data.startswith('edit:'))
async def edit_start(call: CallbackQuery, state: FSMContext):
    task_id = call.data.split(':')[1]
    print(task_id)
    await state.update_data(task_id=task_id)
    await call.message.answer('Что меняем?', reply_markup=buttons.edit_field)
    await call.answer()
    await state.set_state(EditTasks.field)

@router_fsm_edit.callback_query(EditTasks.field, F.data.startswith('field_'))
async def edit_field(call: CallbackQuery, state: FSMContext):
    field = call.data.removeprefix('field_')
    await state.update_data(field=field)
    await call.message.answer('Введите новое значения для поля:')
    await call.answer()
    await state.set_state(EditTasks.new_value)


@router_fsm_edit.message(EditTasks.new_value, F.text)
async def edit_save(message: Message, state: FSMContext):
    data = await state.get_data()

   
    await db.update_task_db(field=data['field'], value=message.text, task_id=data['task_id'])
    await message.answer('товар обновлен')
    await state.clear()