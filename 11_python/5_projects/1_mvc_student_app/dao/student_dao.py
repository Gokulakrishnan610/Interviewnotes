# DAO (Data Access Object): all the SQL is here and nowhere else.
# Every method: open -> run the SQL -> commit if data changed -> close.
import sqlite3

from dao.db import get_connection
from model.student import Student


class StudentDAO:

    # CREATE
    def add_student(self, s):
        con = get_connection()
        try:
            sql = "INSERT INTO students (name, email, age, course) VALUES (?, ?, ?, ?)"
            cur = con.execute(sql, (s.name, s.email, s.age, s.course))
            con.commit()                        # save the change
            s.id = cur.lastrowid                # the id the database gave
            return True
        except sqlite3.IntegrityError:          # the email is already used
            return False
        finally:
            con.close()                         # always close

    # READ all
    def get_all_students(self):
        con = get_connection()
        rows = con.execute("SELECT id, name, email, age, course FROM students").fetchall()
        con.close()

        students = []
        for row in rows:
            students.append(self.make_student(row))
        return students

    # READ one
    def get_student_by_id(self, student_id):
        con = get_connection()
        sql = "SELECT id, name, email, age, course FROM students WHERE id = ?"
        row = con.execute(sql, (student_id,)).fetchone()
        con.close()

        if row is None:
            return None
        return self.make_student(row)

    # UPDATE
    def update_student(self, s):
        con = get_connection()
        try:
            sql = "UPDATE students SET name = ?, email = ?, age = ?, course = ? WHERE id = ?"
            cur = con.execute(sql, (s.name, s.email, s.age, s.course, s.id))
            con.commit()
            return cur.rowcount > 0             # how many rows changed
        except sqlite3.IntegrityError:
            return False
        finally:
            con.close()

    # DELETE
    def delete_student(self, student_id):
        con = get_connection()
        cur = con.execute("DELETE FROM students WHERE id = ?", (student_id,))
        con.commit()
        con.close()
        return cur.rowcount > 0

    # (1, "Arun", "arun@mail.com", 21, "CSE")  ->  Student object
    def make_student(self, row):
        s = Student(row[1], row[2], row[3], row[4])
        s.id = row[0]
        return s
