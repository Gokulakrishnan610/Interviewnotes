# Student Management – Python MVC CRUD (simple version)

The Python version of the [Java MVC student app](../../../01_mvc_crud_student/README.md). You type a menu choice, and the program **C**reates, **R**eads, **U**pdates or **D**eletes a student in a database table.

It uses only the basics: **classes, objects, lists, `if`, `while`, `input` and `print`**. The database is **SQLite**, which comes with Python, so there is **nothing to install**. It is one file, `college.db`, created on the first run.

If any word here is new, read the [OOP section](../../6_oops/01_class_object_init_self.md) first.

## 1. What is MVC?

> **MVC splits a program into three parts so each has one job:** **Model** = data, **View** = what the user sees, **Controller** = connects them and decides what to do.

**Real life, a restaurant:** the menu card and the plate are the **View**, the waiter is the **Controller**, and the kitchen store is the **Model**. You never walk into the kitchen yourself.

| Part | File | Its only job | It must not |
|---|---|---|---|
| Model | `model/student.py` | Hold the data of one student | Print or read the keyboard |
| DAO (part of the model side) | `dao/student_dao.py` | All the SQL | Print or decide |
| View | `view/student_view.py` | `print` and `input` | Write SQL or decide |
| Controller | `controller/student_controller.py` | Check the input and call the others | Write SQL or `print` |

**Why?** Each part is small and easy to understand. You can change the screen without touching the database code, and change the database without touching the screen.

```
1_mvc_student_app/
├── main.py                         <- start here
├── model/student.py                <- MODEL
├── dao/db.py                       <- opens the database, creates the table
├── dao/student_dao.py              <- all SQL
├── view/student_view.py            <- VIEW
└── controller/student_controller.py  <- CONTROLLER
```

## 2. How the parts talk

```mermaid
flowchart LR
    U([User at keyboard])
    V[View<br/>StudentView]
    C[Controller<br/>StudentController]
    D[DAO<br/>StudentDAO]
    DB[(SQLite<br/>college.db)]
    CN[db.py<br/>get_connection]
    U -- types choice --> V
    V -- returns input --> C
    C -- calls CRUD method --> D
    D -- gets connection --> CN
    CN --> DB
    D -- SQL with ? --> DB
    DB -- rows --> D
    D -- Student objects --> C
    C -- data to show --> V
    V -- prints --> U
```

## 3. The table

| Column | Rule | Meaning |
|---|---|---|
| `id` | `PRIMARY KEY AUTOINCREMENT` | The database gives 1, 2, 3 ... |
| `name` | `NOT NULL` | Must have a value |
| `email` | `NOT NULL UNIQUE` | Two students can't share one |
| `age` | | A number |
| `course` | | Text |

## 4. The code, file by file

### Step 1: `model/student.py`

```python
# MODEL: one student = one row of the table. Only data, no logic.
class Student:

    def __init__(self, name, email, age, course):
        self.id = None              # the database gives the id later
        self.name = name
        self.email = email
        self.age = age
        self.course = course
```

One object = one row of the table. A new student has no id until the database gives one.

### Step 2: `dao/db.py`

```python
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
```

`IF NOT EXISTS` means running the app again doesn't remove the old data.

### Step 3: `dao/student_dao.py`

```python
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
```

Every method follows the same steps: **open → run the SQL → commit → close**.

- **`?`** is a place for a value. The values go separately, so typed text can never become part of the SQL. This stops **SQL injection**. Never build SQL with f-strings.
- **`commit()`** saves the change. Without it, the change is lost. `SELECT` doesn't need it.
- **`fetchall()`** gives all rows. **`fetchone()`** gives one row, or `None`.
- **`(student_id,)`** has a comma because `execute` needs a tuple, even for one value.
- **`finally`** closes the database even if there was an error.

| CRUD | Method | SQL | Returns |
|---|---|---|---|
| Create | `add_student(s)` | `INSERT` | `True` or `False` |
| Read all | `get_all_students()` | `SELECT` | A list of students |
| Read one | `get_student_by_id(id)` | `SELECT ... WHERE id = ?` | A student or `None` |
| Update | `update_student(s)` | `UPDATE ... WHERE id = ?` | `True` or `False` |
| Delete | `delete_student(id)` | `DELETE ... WHERE id = ?` | `True` or `False` |

### Step 4: `view/student_view.py`

```python
# VIEW: everything the user sees (print) and types (input).
# No SQL and no decisions here.
from model.student import Student


class StudentView:

    def show_menu(self):
        print()
        print("===== Student Management =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student by ID")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")
        return self.read_number("Enter choice: ")

    def read_student(self):
        name = input("Name   : ")
        email = input("Email  : ")
        age = self.read_number("Age    : ")
        course = input("Course : ")
        return Student(name, email, age, course)

    def read_id(self):
        return self.read_number("Enter student id: ")

    def read_number(self, message):
        try:
            return int(input(message))
        except ValueError:              # the user typed letters
            return -1

    def show_students(self, students):
        if len(students) == 0:
            print("No students found.")
            return
        print("ID | NAME | EMAIL | AGE | COURSE")
        for s in students:
            print(s.id, "|", s.name, "|", s.email, "|", s.age, "|", s.course)

    def show_message(self, message):
        print(message)
```

`read_number` returns `-1` if the user types letters, so the program doesn't crash.

### Step 5: `controller/student_controller.py`

```python
# CONTROLLER: the brain in the middle.
# Asks the view for input, checks it, calls the DAO, and tells the view what to show.
class StudentController:

    def __init__(self, view, dao):
        self.view = view
        self.dao = dao

    def start(self):
        while True:
            choice = self.view.show_menu()
            if choice == 1:
                self.add_student()
            elif choice == 2:
                self.view_all_students()
            elif choice == 3:
                self.search_student()
            elif choice == 4:
                self.update_student()
            elif choice == 5:
                self.delete_student()
            elif choice == 6:
                self.view.show_message("Bye!")
                break
            else:
                self.view.show_message("Invalid choice. Try again.")

    def is_valid(self, s):
        if s.name == "" or s.email == "":
            self.view.show_message("Name and email are required.")
            return False
        if s.age <= 0:
            self.view.show_message("Age must be positive.")
            return False
        return True

    def add_student(self):
        s = self.view.read_student()
        if not self.is_valid(s):
            return
        if self.dao.add_student(s):
            self.view.show_message(f"Student added with id {s.id}.")
        else:
            self.view.show_message("This email is already used.")

    def view_all_students(self):
        students = self.dao.get_all_students()
        self.view.show_students(students)

    def search_student(self):
        student_id = self.view.read_id()
        s = self.dao.get_student_by_id(student_id)
        if s is None:
            self.view.show_message("No student found.")
        else:
            self.view.show_students([s])

    def update_student(self):
        student_id = self.view.read_id()
        if self.dao.get_student_by_id(student_id) is None:
            self.view.show_message("No student found.")
            return
        s = self.view.read_student()
        s.id = student_id
        if not self.is_valid(s):
            return
        if self.dao.update_student(s):
            self.view.show_message("Student updated.")
        else:
            self.view.show_message("This email is already used.")

    def delete_student(self):
        student_id = self.view.read_id()
        if self.dao.delete_student(student_id):
            self.view.show_message("Student deleted.")
        else:
            self.view.show_message("No student found.")
```

The checks (name is required, age is positive) live here, because they are **decisions**.

### Step 6: `main.py`

```python
# Starts the app. Run from this folder:  python3 main.py
from controller.student_controller import StudentController
from dao.db import create_table
from dao.student_dao import StudentDAO
from view.student_view import StudentView

create_table()
view = StudentView()
dao = StudentDAO()
controller = StudentController(view, dao)
controller.start()
```

`main.py` creates the view and the DAO and **gives them** to the controller. This is called **dependency injection**.

## 5. One request from start to end: add a student

```mermaid
sequenceDiagram
    actor User
    participant View as StudentView
    participant Ctrl as StudentController
    participant DAO as StudentDAO
    participant DB as SQLite
    User->>View: chooses 1
    View-->>Ctrl: show_menu() returns 1
    Ctrl->>View: read_student()
    User->>View: types name, email, age, course
    View-->>Ctrl: Student(name, email, age, course)
    Ctrl->>Ctrl: is_valid(student)
    Ctrl->>DAO: add_student(student)
    DAO->>DB: INSERT ... VALUES (?, ?, ?, ?)
    DB-->>DAO: new id
    DAO-->>Ctrl: True (student.id is set)
    Ctrl->>View: show_message("Student added with id 1.")
```

## 6. Run it

```bash
cd 11_python/5_projects/1_mvc_student_app
python3 main.py
```

A real session. The menu is printed before every choice, but it is shown only once here:

```text
===== Student Management =====
1. Add Student
2. View All Students
3. Search Student by ID
4. Update Student
5. Delete Student
6. Exit
Enter choice: 1
Name   : Arun
Email  : arun@mail.com
Age    : 21
Course : CSE
Student added with id 1.

Enter choice: 1
Name   : Divya
Email  : divya@mail.com
Age    : 20
Course : ECE
Student added with id 2.
Enter choice: 1
Name   : Copy
Email  : arun@mail.com
Age    : 22
Course : IT
This email is already used.
Enter choice: 1
Name   : Kid
Email  : kid@mail.com
Age    : 0
Course : CSE
Age must be positive.
Enter choice: 2
ID | NAME | EMAIL | AGE | COURSE
1 | Arun | arun@mail.com | 21 | CSE
2 | Divya | divya@mail.com | 20 | ECE
Enter choice: 3
Enter student id: 2
ID | NAME | EMAIL | AGE | COURSE
2 | Divya | divya@mail.com | 20 | ECE
Enter choice: 4
Enter student id: 1
Name   : Arun Kumar
Email  : arun.k@mail.com
Age    : 22
Course : CSE
Student updated.
Enter choice: 5
Enter student id: 2
Student deleted.
Enter choice: 5
Enter student id: 9
No student found.
Enter choice: abc
Invalid choice. Try again.
Enter choice: 2
ID | NAME | EMAIL | AGE | COURSE
1 | Arun Kumar | arun.k@mail.com | 22 | CSE
Enter choice: 6
Bye!
```

## 7. Interview questions
1. **What is MVC, and why use it?** Three parts with one job each. It is easier to read, change and test.
2. **Where is the validation?** In the controller.
3. **What is a DAO?** A class that has all the SQL. The rest of the program doesn't know which database is used.
4. **How do you prevent SQL injection?** Use `?` and pass the values separately.
5. **What does `commit()` do?** Saves the changes permanently.
6. **`fetchone` vs `fetchall`?** One row or `None`; a list of all rows.
7. **How do you handle a duplicate email?** The column is `UNIQUE`, so the database raises `IntegrityError`. The DAO catches it and returns `False`.
8. **SQLite vs MySQL?** SQLite is one file with no server, good for small apps. MySQL is a server for many users at once.
9. **How would you move to MySQL?** Change the connection in `db.py`, the `AUTOINCREMENT` word, the error class, and `?` to `%s` in the DAO. The view and the controller stay the same.
10. **How would you make it a web app?** Replace the view with Flask web pages. The model and the DAO stay the same.

## 8. 60-second explanation (say this in the interview)
> "I built a student management app in Python with MVC and SQLite. The **Student** class holds the data. **StudentDAO** has all the SQL for add, list, search, update and delete, and it uses question marks for the values to stop SQL injection. **StudentView** does all the input and printing. **StudentController** is in the middle: it reads the choice, checks the input, calls the DAO and tells the view what to show. Because the parts are separate, I can change the screen or the database without rewriting the rest."
