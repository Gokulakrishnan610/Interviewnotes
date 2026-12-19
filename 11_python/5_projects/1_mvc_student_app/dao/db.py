# Gives a database connection from ONE place.
# To move to MySQL or PostgreSQL later, only this file changes.
import os
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
DB_PATH = os.environ.get("STUDENT_DB", str(HERE / "college.db"))


def get_connection():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row             # rows can be read by column name: row["name"]
    return con


def create_tables():
    with get_connection() as con:
        con.executescript((HERE / "schema.sql").read_text())
