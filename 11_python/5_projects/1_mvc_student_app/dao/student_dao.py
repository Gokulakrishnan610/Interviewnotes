# DAO (Data Access Object): ALL the SQL lives here, nowhere else.
# Every method: get a connection -> run SQL with ? placeholders -> map rows to Student.
import sqlite3

from dao.db import get_connection
from model.student import Student


class StudentDAO:

    def add_student(self, s):
        sql = "INSERT INTO students (name, email, age, course) VALUES (?, ?, ?, ?)"
        try:
            with get_connection() as con:          # commits on success, rolls back on error
                cur = con.execute(sql, (s.name, s.email, s.age, s.course))
                s.id = cur.lastrowid               # the id the database generated
                return True
        except sqlite3.IntegrityError as e:        # duplicate email, age <= 0
            print("DB error:", e)
            return False

    def get_all_students(self):
        with get_connection() as con:
            rows = con.execute("SELECT * FROM students ORDER BY id").fetchall()
        return [self._to_student(r) for r in rows]

    def get_student_by_id(self, sid):
        with get_connection() as con:
            row = con.execute("SELECT * FROM students WHERE id = ?", (sid,)).fetchone()
        return self._to_student(row) if row else None

    def update_student(self, s):
        sql = "UPDATE students SET name = ?, email = ?, age = ?, course = ? WHERE id = ?"
        try:
            with get_connection() as con:
                cur = con.execute(sql, (s.name, s.email, s.age, s.course, s.id))
                return cur.rowcount > 0            # rows changed
        except sqlite3.IntegrityError as e:
            print("DB error:", e)
            return False

    def delete_student(self, sid):
        with get_connection() as con:
            cur = con.execute("DELETE FROM students WHERE id = ?", (sid,))
            return cur.rowcount > 0

    @staticmethod
    def _to_student(row):
        return Student(row["name"], row["email"], row["age"], row["course"], row["id"])
