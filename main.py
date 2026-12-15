import asyncio
import logging
from handlers import commands, echo, fsm_add_task
from config import bot, dp
from database.drinks_db import db as drinks_db
from database.tasks_db import db as tasks_db
from aiogram.types import BotCommand

async def set_command():
    commands = [
        BotCommand(command='start', description='Зпускает бот'),
        BotCommand(command='mem', description='Отправляет мем'),
        BotCommand(command='time', description='точная дата и время'),
        BotCommand(command='random', description='рандомное число до 100'),
        BotCommand(command='menu', description='все команды'),
        BotCommand(command='tasks', description='Вывод всех задач')


    ]


async def on_startup():
    await drinks_db.init_db()
    await set_command()
    await tasks_db.init_db()

    # await bot.send_message(chat_id='ТВОЙ_CHAT_ID', text="Бот включен!")


dp.include_router(router=commands.router_commands)
dp.include_router(router=fsm_add_task.router_fsm)
dp.include_router(router=echo.router_echo)

dp.startup.register(on_startup)


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(dp.start_polling(bot))