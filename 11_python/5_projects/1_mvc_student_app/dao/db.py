# Opens the database. To use MySQL later, mainly this file changes.
import sqlite3


def get_connection():
    return sqlite3.connect("college.db")        # the file is created if it doesn't exist


def create_table():
    con = get_connection()
    con.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id     INTEGER PRIMARY KEY AUTOINCREMENT,
            name   TEXT NOT NULL,
            email  TEXT NOT NULL UNIQUE,
            age    INTEGER,
            course TEXT
        )
    """)
    con.commit()
    con.close()
