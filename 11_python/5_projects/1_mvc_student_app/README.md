# Student Management – Python MVC CRUD with SQLite

The Python version of the [Java MVC student app](../../../01_mvc_crud_student/README.md). It is a small **backend-only** console project: you type a menu choice, and the program does **C**reate / **R**ead / **U**pdate / **D**elete on a database table.

It uses **SQLite** through Python's built-in `sqlite3` module, so there is **nothing to install**: no MySQL server, no driver jar. The database is one file, `college.db`, created on the first run. The code is plain Python: classes, a dataclass, dicts, `input()`, f-strings, `try/except`, `with`.

---

## 1. Folder structure

```
1_mvc_student_app/
├── schema.sql                      <- creates the table (run automatically)
├── main.py                         <- entry point: creates and connects the objects
├── model/
│   └── student.py                  <- MODEL: a @dataclass, one row of the table
├── dao/
│   ├── db.py                       <- gives a database connection, creates tables
│   └── student_dao.py              <- all SQL lives here (CRUD methods)
├── controller/
│   └── student_controller.py       <- CONTROLLER: validation and decisions
└── view/
    └── student_view.py             <- VIEW: input() and print()
```

## 2. What is MVC? (the one-line answer)

> **MVC splits a program into three parts so each has one job:** **Model** = data, **View** = what the user sees, **Controller** = connects them and decides what to do.

| Part | In this project | Its only job | It must not |
|---|---|---|---|
| Model | `Student` (+ `StudentDAO` for DB access) | Hold data, read and write the DB | print, or read the keyboard |
| View | `StudentView` | Print menus and results, read input | write SQL or make decisions |
| Controller | `StudentController` | Take input → validate → call the DAO → send the result to the view | write SQL or call `print` |

**Why?** Each part is small; you can swap the console view for a Flask web page, or SQLite for MySQL, without touching the other parts; each part can be tested alone; a team can work on different parts.

**Where does the DAO fit?** It is part of the Model layer. "I put all the SQL in a DAO so it lives in exactly one place."

## 3. Architecture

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

## 4. Class diagram

```mermaid
classDiagram
    class Student {
        <<dataclass>>
        +name str
        +email str
        +age int
        +course str
        +id int
    }
    class StudentView {
        +show_menu() int
        +read_student_details() Student
        +read_id() int
        +show_students(list)
        +show_message(str)
        +read_int(prompt)$ int
    }
    class StudentController {
        -view StudentView
        -dao StudentDAO
        +start()
        +add_student()
        +view_all_students()
        +search_student()
        +update_student()
        +delete_student()
    }
    class StudentDAO {
        +add_student(Student) bool
        +get_all_students() list
        +get_student_by_id(int) Student
        +update_student(Student) bool
        +delete_student(int) bool
    }
    class db {
        <<module>>
        +get_connection() Connection
        +create_tables()
    }
    StudentController --> StudentView : has-a
    StudentController --> StudentDAO : has-a
    StudentDAO ..> db : uses
    StudentDAO ..> Student : maps rows to
    StudentView ..> Student : displays
```

`main.py` creates the view and the DAO and **passes them into** the controller: this is **dependency injection** (the simple version, with no framework).

## 5. Database

```sql
CREATE TABLE IF NOT EXISTS students (
    id     INTEGER PRIMARY KEY AUTOINCREMENT,
    name   TEXT    NOT NULL,
    email  TEXT    NOT NULL UNIQUE,
    age    INTEGER CHECK (age > 0),
    course TEXT
);
```

| Keyword | Meaning |
|---|---|
| `PRIMARY KEY AUTOINCREMENT` | The database gives 1, 2, 3 ... automatically; we read it back with `cursor.lastrowid` |
| `NOT NULL` | The column must have a value |
| `UNIQUE` | Two students can't share an email (the insert raises `sqlite3.IntegrityError`) |
| `CHECK (age > 0)` | A rule the database itself enforces |

## 6. File-by-file walkthrough

### `model/student.py`
A `@dataclass` writes `__init__`, `__repr__` and `__eq__` from the fields. `id: int | None = None` means a new student has no id until the database gives one. (In Java this is the POJO with getters and setters; Python doesn't need getters.)

### `dao/db.py`
- `sqlite3.connect(path)` opens (or creates) the database file.
- `con.row_factory = sqlite3.Row` lets the DAO read `row["name"]` instead of `row[1]`.
- The path can be changed with the `STUDENT_DB` environment variable (handy for tests).
- To move to MySQL, only this file changes (use `mysql-connector-python` or `pymysql`; the placeholder becomes `%s`).

### `dao/student_dao.py`: the 4 steps of every DAO method
1. Write SQL with `?` placeholders.
2. `with get_connection() as con:` opens a transaction that **commits on success and rolls back on an exception**.
3. `con.execute(sql, (values,))`; the values go separately from the SQL, which **prevents SQL injection**.
4. Map rows to `Student` objects (`fetchall()` for many, `fetchone()` for one), or check `cursor.rowcount` for update and delete.

| CRUD | Method | SQL | Returns |
|---|---|---|---|
| Create | `add_student(s)` | `INSERT INTO students (...) VALUES (?, ?, ?, ?)` | `True`/`False`, and sets `s.id` |
| Read all | `get_all_students()` | `SELECT * FROM students ORDER BY id` | list of `Student` |
| Read one | `get_student_by_id(sid)` | `SELECT * FROM students WHERE id = ?` | `Student` or `None` |
| Update | `update_student(s)` | `UPDATE students SET ... WHERE id = ?` | `True` if a row changed |
| Delete | `delete_student(sid)` | `DELETE FROM students WHERE id = ?` | `True` if a row was deleted |

**Never** build SQL with f-strings: `f"... WHERE name = '{name}'"` lets input like `x' OR '1'='1` change the query.

### `controller/student_controller.py`
- The menu uses a **dict of methods** (`{1: self.add_student, ...}`) instead of a long `if-elif`: the Pythonic switch.
- **Validation lives here** (name and email required, age > 0): it is a business rule.
- Update first checks that the student exists before asking for new details.

### `view/student_view.py`
- `read_int` wraps `int(input())` in `try/except ValueError`, so typing `abc` returns `-1` instead of crashing.
- f-string widths such as `{s.name:<15}` print a neat table (left-aligned, width 15).

### `main.py`
Creates the tables, builds the objects and calls `start()`. The `if __name__ == "__main__":` guard means importing `main` (for tests) doesn't start the menu.

## 7. One request end to end: add a student

```mermaid
sequenceDiagram
    actor User
    participant View as StudentView
    participant Ctrl as StudentController
    participant DAO as StudentDAO
    participant DB as SQLite
    User->>View: chooses 1
    View-->>Ctrl: show_menu() returns 1
    Ctrl->>View: read_student_details()
    User->>View: types name, email, age, course
    View-->>Ctrl: Student(name, email, age, course)
    Ctrl->>Ctrl: validate
    Ctrl->>DAO: add_student(student)
    DAO->>DB: INSERT ... VALUES (?, ?, ?, ?)
    DB-->>DAO: new id
    DAO-->>Ctrl: True (student.id is set)
    Ctrl->>View: show_message("Student added with id 1.")
```

## 8. How to run

```bash
cd 11_python/5_projects/1_mvc_student_app
python3 main.py
```

Needs Python 3.10 or newer (for the `int | None` type hint). A real session (the menu, shown once here, is printed before every choice):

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
DB error: UNIQUE constraint failed: students.email
Could not add student.
Enter choice: 1
Name   : Kid
Email  : kid@mail.com
Age    : 0
Course : CSE
Age must be positive.
Enter choice: 2
ID   NAME           EMAIL                 AGE  COURSE
1    Arun           arun@mail.com         21   CSE
2    Divya          divya@mail.com        20   ECE
Enter choice: 4
Enter student id: 1
Enter new details:
Name   : Arun Kumar
Email  : arun.k@mail.com
Age    : 22
Course : CSE
Student updated successfully.
Enter choice: 5
Enter student id: 2
Student deleted successfully.
Enter choice: 5
Enter student id: 9
No student found with id 9
Enter choice: abc
Invalid choice. Try again.
Enter choice: 2
ID   NAME           EMAIL                 AGE  COURSE
1    Arun Kumar     arun.k@mail.com       22   CSE
Enter choice: 6
Bye!
```

## 9. Interview questions
1. **What is MVC, and why use it?** Section 2.
2. **Where is the business logic?** In the controller (validation). The DAO only talks to the database.
3. **What is a DAO, and why separate it?** All SQL in one class; change the database without touching the rest.
4. **How do you prevent SQL injection in Python?** Parameterised queries: `execute(sql, params)` with `?` (sqlite3) or `%s` (MySQL drivers). Never f-strings.
5. **What does `with connection:` do in sqlite3?** Commits the transaction if the block succeeds, rolls back if it raises. (It does **not** close the connection.)
6. **`fetchone` vs `fetchall` vs iterating the cursor?** One row or `None` vs a list of all rows vs one row at a time (best for big results).
7. **SQLite vs MySQL?** SQLite is a library and a file: no server, great for small apps, tests and mobile. MySQL is a server for many users writing at once.
8. **How would you make it a web app?** Replace `StudentView` with Flask or FastAPI routes that return HTML or JSON; the controller, DAO and model stay. (In Django, the ORM replaces the DAO.)
9. **How would you improve it?** A `StudentService` layer, an ORM such as SQLAlchemy, unit tests that point `STUDENT_DB` at a temporary file, search by name, pagination with `LIMIT ? OFFSET ?`, logging instead of `print` in the DAO.

## 10. 60-second explanation (say this in the interview)
> "I built a student management system in Python using MVC with SQLite. **Student** is a dataclass. **StudentDAO** holds all the SQL for add, list, search, update and delete; it uses parameterised queries to prevent SQL injection and maps rows into Student objects. **db.py** gives connections from one place, so moving to MySQL changes one file. **StudentView** does all input and printing. **StudentController** sits in the middle: it reads the choice, validates the input, calls the DAO and tells the view what to show. Because the layers are separate, I could swap the console for a Flask front end without touching the database code."
