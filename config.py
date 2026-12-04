from aiogram import Bot, Dispatcher
from decouple import config


TOKEN = config("BOT_TOKEN")
bot = Bot(token = TOKEN)

dp = Dispatcher()