import sqlite3


create_table_query = """
    CREATE TABLE IF NOT EXISTS users(
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        age INTEGER NOT NULL
    )
"""
db = None

def init_db():
    global db
    db = sqlite3.connect("users_db.db")
    cursor = db.cursor()
    cursor.execute(create_table_query)
    db.commit()
    return db 

def get_db():
    if db:
        return db
    return init_db()