-- SQLite schema. db.py runs this automatically on start.
CREATE TABLE IF NOT EXISTS students (
    id     INTEGER PRIMARY KEY AUTOINCREMENT,
    name   TEXT    NOT NULL,
    email  TEXT    NOT NULL UNIQUE,
    age    INTEGER CHECK (age > 0),
    course TEXT
);
