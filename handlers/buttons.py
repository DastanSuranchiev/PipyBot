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
        KeyboardButton(text='/tasks')
        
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