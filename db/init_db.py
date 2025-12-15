import sqlite3

DB_PATH = "intel.db"

with sqlite3.connect(DB_PATH) as conn:
    with open("db/create_tables.sql", "r", encoding="utf8") as f:
        sql = f.read()
        conn.executescript(sql)

print("Database initialized successfully!")
