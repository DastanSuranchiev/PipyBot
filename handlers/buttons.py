from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


main_buttons = ReplyKeyboardMarkup(
    keyboard=[
        [
        KeyboardButton(text='/start'), 
        KeyboardButton(text='/mem'), 
        KeyboardButton(text='/time'),
        KeyboardButton(text='/random'),
        KeyboardButton(text='/add_task')
        
        ]
    ],
    resize_keyboard=True
)