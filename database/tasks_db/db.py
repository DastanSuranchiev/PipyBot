import aiosqlite
from database.tasks_db import queries

path_db = "database/bot.db"


async def init_db():
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.table_task)
        await conn.execute(queries.table_task_detail)

        await conn.commit()

    print("База данных подключена!")


async def add_task_db(name, photo, description, deadline, duration, task_id):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.insert_task, (name, photo, task_id))
        await conn.execute(queries.insert_task_detail, (description, deadline, duration, task_id))
        await conn.commit()


async def get_task():
    async with aiosqlite.connect(path_db) as conn:
        cursor = await conn.execute(queries.get_task)
        tasks = await cursor.fetchall()

    return tasks