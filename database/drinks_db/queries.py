table_drinks = """
    CREATE TABLE IF NOT EXISTS drinks(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        price INTEGER,
        description TEXT,
        photo TEXT
    
    )
"""

insert_drinks = "INSERT INTO drinks(name, price, description, photo) VALUES (?,?,?,?)"


