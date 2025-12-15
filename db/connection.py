import sqlite3
from config import DB_PATH


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
    CREATE TABLE IF NOT EXISTS soldiers (
        personal_number INTEGER PRIMARY KEY,
        first_name VARCHAR(10) NOT NULL,
        last_name VARCHAR(10) NOT NULL,
        gender VARCHAR(10),
        city VARCHAR(10),
        distance_from_base INTEGER,
        placement_status VARCHAR(10)
    );
    """
    )

    cur.execute(
        """
    CREATE TABLE IF NOT EXISTS house (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        dorm_a VARCHAR(10) NOT NULL,
        dorm_b VARCHAR(10) NOT NULL,
    );
    """
    )

    conn.commit()
    conn.close()
