import aiosqlite
from database.drinks_db import queries

path_db = "database/bot.db"

async def init_db():
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.table_drinks)
        await conn.commit()

    print("База данный подключена!")


async def add_drinks_db(name, price, description, photo):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.insert_drinks, (name, price, description, photo))
        await conn.commit()