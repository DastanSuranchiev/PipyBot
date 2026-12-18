table_books = """
    CREATE TABLE IF NOT EXISTS books(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        book_id INTEGER NOT NULL,
        name TEXT,
        author TEXT
    )
"""

insert_book = """INSERT INTO books(name, author, book_id) VALUES (?, ?, ?)"""


table_books_detail = """
    CREATE TABLE IF NOT EXISTS books_detail(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        book_id INTEGER NOT NULL,
        genre TEXT
    )
"""

insert_book_detail = """INSERT INTO books_detail(genre, book_id) VALUES (?, ?)"""


get_book = """
    SELECT name, author, genre, bk.book_id
    FROM books bk
    INNER JOIN books_detail bkd ON bk.book_id = bkd.book_id
"""