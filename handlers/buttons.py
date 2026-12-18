from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

main_buttons = ReplyKeyboardMarkup(
    keyboard=[
        [
        KeyboardButton(text='/start'), 
        KeyboardButton(text='/mem'), 
        KeyboardButton(text='/time'),
        KeyboardButton(text='/random'),
        KeyboardButton(text='/add_task'),
        KeyboardButton(text='/menu'),
        KeyboardButton(text='/add_drink'),
        KeyboardButton(text='/tasks'),
        KeyboardButton(text='/add_book')
        
        ]
    ],
    resize_keyboard=True
)
   


about_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="О нас",
                callback_data="about"
            )
        ]
    ]
)



def task_action(task_id):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text='Редактировать', callback_data=f'edit:{task_id}')],
            [InlineKeyboardButton(text='Удалить', callback_data=f'delete:{task_id}')]
            
        ]
    )





edit_field = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text='Название', callback_data='field_name')],
        [InlineKeyboardButton(text='Описание', callback_data='field_description'), InlineKeyboardButton(text='Дедлайн', callback_data='field_deadline'), InlineKeyboardButton(text='Продолжительность', callback_data='field_duration')]
    ]
)


def confirm_delete(task_id):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text='Да, удалить',
                    callback_data=f'confirm_delete:{task_id}'
                ),
                InlineKeyboardButton(
                    text='Отмена',
                    callback_data=f'cancel_delete:{task_id}'
                )
            ]
        ]
    )