# Student Management – Java MVC CRUD with MySQL (JDBC)

A small **backend-only** console project. You type a menu choice, and the program does
**C**reate / **R**ead / **U**pdate / **D**elete on a MySQL table using plain JDBC.
It uses only basic Java: classes, constructors, getters/setters, `ArrayList`, `Scanner`,
`switch`, `try/catch/finally`. No frameworks (no Spring, no Hibernate).

Read this file top to bottom once, then open the code next to it. Every section
tells you **what** the piece is, **why** it exists, and **how to explain it in an interview**.

---

## 1. Folder structure

```
01_mvc_crud_student/
├── schema.sql                     <- creates the database + table
├── lib/                           <- put mysql-connector-j-x.x.x.jar here
└── src/
    ├── Main.java                  <- entry point, wires everything
    ├── model/
    │   └── Student.java           <- MODEL  : data class (one row of the table)
    ├── dao/
    │   ├── DBConnection.java      <- gives a JDBC Connection
    │   └── StudentDAO.java        <- all SQL lives here (CRUD methods)
    ├── controller/
    │   └── StudentController.java <- CONTROLLER : the logic in the middle
    └── view/
        └── StudentView.java       <- VIEW  : Scanner input + System.out output
```

---

## 2. What is MVC? (the one-line answer)

> **MVC splits a program into three parts so each part has only one job:**
> **Model** = data, **View** = what the user sees, **Controller** = connects them and decides what to do.

| Part | In this project | Its ONLY job | It must NOT |
|------|-----------------|--------------|-------------|
| Model | `Student` (+ `StudentDAO` for DB access) | Hold data / read-write DB | print anything, read keyboard |
| View | `StudentView` | Print menu/results, read input | write SQL, make decisions |
| Controller | `StudentController` | Take input → validate → call DAO → send result to View | write SQL, use `System.out` |

**Why do this?** (interviewers love this question)
1. **Separation of concerns** – each class is small and easy to understand.
2. **Easy to change** – swap the console View for a web page; Model and DAO stay the same.
   Swap MySQL for PostgreSQL; only `DBConnection` changes.
3. **Easy to test** – you can test the DAO without the menu, or the controller with a fake DAO.
4. **Team work** – one person on UI, one on DB, no conflict.

### Where does DAO fit?
Strictly, MVC has only 3 parts. In real projects the "Model" side is split into:
- **Entity / POJO** (`Student`) – just data.
- **DAO** (`StudentDAO`) – the code that saves/loads that data.

So say: *"DAO is part of the Model layer; I separated it so SQL is in exactly one place."*

---

## 3. Architecture diagram

```mermaid
flowchart LR
    U([User at keyboard])
    V[View<br/>StudentView]
    C[Controller<br/>StudentController]
    D[DAO<br/>StudentDAO]
    M[Model<br/>Student]
    DB[(MySQL<br/>college.students)]
    CN[DBConnection]

    U -- types choice --> V
    V -- returns input --> C
    C -- calls CRUD method --> D
    D -- gets connection --> CN
    CN --> DB
    D -- SQL via JDBC --> DB
    DB -- ResultSet --> D
    D -- Student objects --> C
    C -- data to show --> V
    V -- prints --> U
    M -. used by .- V
    M -. used by .- C
    M -. used by .- D
```

Same thing as plain text (draw this on the whiteboard):

```
 User
  │  types
  ▼
┌──────────┐  input   ┌──────────────┐  method call  ┌────────────┐   SQL    ┌─────────┐
│   VIEW   │ ───────► │  CONTROLLER  │ ────────────► │    DAO     │ ───────► │  MySQL  │
│ (Scanner,│ ◄─────── │ (validation, │ ◄──────────── │ (JDBC code)│ ◄─────── │  table  │
│  print)  │  result  │  decisions)  │ Student objs  └────────────┘ ResultSet└─────────┘
└──────────┘          └──────────────┘
          ▲                   ▲                         ▲
          └──────── all pass Student (MODEL) objects ───┘
```

---

## 4. Class diagram

```mermaid
classDiagram
    class Main {
        +main(String[] args)
    }
    class Student {
        -int id
        -String name
        -String email
        -int age
        -String course
        +getters()
        +setters()
        +toString() String
    }
    class StudentView {
        -Scanner sc
        +showMenu() int
        +readStudentDetails() Student
        +readId() int
        +showStudents(List~Student~)
        +showStudent(Student)
        +showMessage(String)
    }
    class StudentController {
        -StudentView view
        -StudentDAO dao
        +start()
        -addStudent()
        -viewAllStudents()
        -searchStudent()
        -updateStudent()
        -deleteStudent()
    }
    class StudentDAO {
        +addStudent(Student) boolean
        +getAllStudents() List~Student~
        +getStudentById(int) Student
        +updateStudent(Student) boolean
        +deleteStudent(int) boolean
        -close(Connection, PreparedStatement, ResultSet)
    }
    class DBConnection {
        -String URL
        -String USER
        -String PASSWORD
        +getConnection()$ Connection
    }

    Main ..> StudentController : creates
    Main ..> StudentView : creates
    Main ..> StudentDAO : creates
    StudentController --> StudentView : has-a
    StudentController --> StudentDAO : has-a
    StudentDAO ..> DBConnection : uses
    StudentDAO ..> Student : maps rows to
    StudentView ..> Student : displays
```

**Key point:** `StudentController` **has-a** `StudentView` and **has-a** `StudentDAO`
(composition). They are passed in through the constructor — this is called
**constructor injection / dependency injection** (the simple, no-framework version).

---

## 5. Database

`schema.sql`:

```sql
CREATE DATABASE IF NOT EXISTS college;
USE college;

CREATE TABLE IF NOT EXISTS students (
    id     INT PRIMARY KEY AUTO_INCREMENT,
    name   VARCHAR(100) NOT NULL,
    email  VARCHAR(100) NOT NULL UNIQUE,
    age    INT,
    course VARCHAR(50)
);
```

```mermaid
erDiagram
    STUDENTS {
        INT id PK "AUTO_INCREMENT"
        VARCHAR name "NOT NULL"
        VARCHAR email "NOT NULL, UNIQUE"
        INT age
        VARCHAR course
    }
```

| Keyword | Meaning |
|---------|---------|
| `PRIMARY KEY` | Unique id for each row, cannot be NULL |
| `AUTO_INCREMENT` | MySQL gives 1, 2, 3… automatically – we never set `id` on insert |
| `NOT NULL` | Column must have a value |
| `UNIQUE` | Two students cannot have the same email (insert fails → our DAO prints the error and returns `false`) |

**Table ↔ class mapping** (this is what the DAO does by hand):

| Column | Java field | JDBC getter | JDBC setter |
|--------|-----------|-------------|-------------|
| id | `int id` | `rs.getInt("id")` | `ps.setInt(..)` |
| name | `String name` | `rs.getString("name")` | `ps.setString(..)` |
| email | `String email` | `rs.getString("email")` | `ps.setString(..)` |
| age | `int age` | `rs.getInt("age")` | `ps.setInt(..)` |
| course | `String course` | `rs.getString("course")` | `ps.setString(..)` |

---

## 6. File-by-file walkthrough

### 6.1 `model/Student.java` – the Model (POJO)

```java
public class Student {
    private int id;          // private = nobody outside can touch it directly
    private String name;
    ...
    public Student(String name, String email, int age, String course) { ... } // for INSERT
    public Student(int id, String name, String email, int age, String course) { ... } // for SELECT
    public String getName() { return name; }
    public void setName(String name) { this.name = name; }
}
```

Concepts to name in the interview:
- **POJO** – Plain Old Java Object: only fields + constructors + getters/setters.
- **Encapsulation** – fields are `private`, accessed through public getters/setters.
- **Constructor overloading** – two constructors with different parameters.
  The one *without* `id` is for new students (DB generates the id).
- **`this` keyword** – `this.name = name;` means "the field `name` = the parameter `name`".
- **`toString()` with `@Override`** – overrides `Object.toString()` so printing a Student is readable.

### 6.2 `dao/DBConnection.java` – getting a connection

```java
private static final String URL = "jdbc:mysql://localhost:3306/college";
public static Connection getConnection() throws SQLException {
    return DriverManager.getConnection(URL, USER, PASSWORD);
}
```

- **JDBC URL format:** `jdbc:mysql://<host>:<port>/<database>`
- `static` → call it without creating an object: `DBConnection.getConnection()`.
- `final` → constant, cannot be changed.
- `throws SQLException` → the caller must handle the error (checked exception).
- `DriverManager` finds the MySQL driver automatically (from the jar in `lib/`).
  In very old code you will see `Class.forName("com.mysql.cj.jdbc.Driver");` – since JDBC 4 it is not needed, but you can mention it.

### 6.3 `dao/StudentDAO.java` – the CRUD + JDBC code

Every DAO method follows **the same 6 steps**. Learn this pattern once and you know all of them:

```mermaid
flowchart TD
    A[1. Write SQL with ? placeholders] --> B[2. Get Connection<br/>DBConnection.getConnection]
    B --> C[3. con.prepareStatement sql]
    C --> D[4. Fill the ? with ps.setXxx index, value]
    D --> E{Query type?}
    E -- INSERT / UPDATE / DELETE --> F[5a. ps.executeUpdate<br/>returns int = rows affected]
    E -- SELECT --> G[5b. ps.executeQuery<br/>returns ResultSet]
    G --> H[loop: while rs.next<br/>rs.getXxx column → new Student]
    F --> I[6. finally: close rs, ps, con]
    H --> I
```

| CRUD | Method | SQL | JDBC call | Returns |
|------|--------|-----|-----------|---------|
| Create | `addStudent(Student)` | `INSERT INTO students (name,email,age,course) VALUES (?,?,?,?)` | `executeUpdate()` | `boolean` |
| Read all | `getAllStudents()` | `SELECT * FROM students` | `executeQuery()` | `List<Student>` |
| Read one | `getStudentById(int)` | `SELECT * FROM students WHERE id = ?` | `executeQuery()` | `Student` or `null` |
| Update | `updateStudent(Student)` | `UPDATE students SET name=?,email=?,age=?,course=? WHERE id=?` | `executeUpdate()` | `boolean` |
| Delete | `deleteStudent(int)` | `DELETE FROM students WHERE id = ?` | `executeUpdate()` | `boolean` |

Important JDBC ideas:

- **`PreparedStatement` vs `Statement`** (very common question):
  - `PreparedStatement` uses `?` placeholders → values are sent separately from the SQL →
    **prevents SQL injection**, and the DB can reuse the compiled query (faster).
  - `Statement` builds SQL by string concat (`"... WHERE id = " + id`) → unsafe.
- **`?` index starts at 1**, not 0. `ps.setString(1, name)` fills the first `?`.
- **`executeUpdate()`** → for INSERT/UPDATE/DELETE → returns number of rows changed.
  We return `rows > 0` as success.
- **`executeQuery()`** → for SELECT → returns a `ResultSet` (a cursor over rows).
- **`rs.next()`** → moves to the next row; returns `false` when no rows left.
  - `while (rs.next())` for many rows, `if (rs.next())` for one row.
- **`finally` + `close()`** → runs whether the query succeeded or failed, so connections are
  never leaked. Close in reverse order: `ResultSet` → `PreparedStatement` → `Connection`.
  (Newer syntax "try-with-resources" does this automatically – mention it as an improvement.)
- **`catch (SQLException e)`** → DB errors (wrong password, duplicate email, DB down)
  are caught here; the method returns `false`/empty list instead of crashing.

### 6.4 `controller/StudentController.java` – the Controller

```java
private StudentView view;
private StudentDAO dao;

public StudentController(StudentView view, StudentDAO dao) { ... } // dependency injection

public void start() {
    while (running) {
        int choice = view.showMenu();
        switch (choice) {
            case 1: addStudent(); break;
            ...
        }
    }
}
```

- **Menu loop** – `while` + `switch`; `break` after each case, `default` for invalid input.
- **Validation lives here** – e.g. name/email not empty, age > 0. That is a *business rule*,
  so it belongs to the controller, not the view or DAO.
- **Update flow** first checks the student exists (`getStudentById`) before asking for new data.
- The controller **never** writes SQL and **never** calls `System.out` → that's the whole point of MVC.

### 6.5 `view/StudentView.java` – the View

- `Scanner sc = new Scanner(System.in);` – reads keyboard input.
- `readInt()` reads a full line and uses `Integer.parseInt` inside `try/catch
  (NumberFormatException)` → typing "abc" returns `-1` instead of crashing.
  (Reading whole lines also avoids the classic `nextInt()` + `nextLine()` newline bug.)
- `System.out.printf("%-5d %-20s ...%n", ...)` – formatted table output.
  `%-20s` = left-aligned string, width 20. `%d` = integer. `%n` = new line.
- **Enhanced for loop:** `for (Student s : list)`.

### 6.6 `Main.java` – wiring

```java
StudentView view = new StudentView();
StudentDAO dao = new StudentDAO();
StudentController controller = new StudentController(view, dao);
controller.start();
```

Main only **creates** objects and **connects** them. No logic.

---

## 7. One request end-to-end (sequence diagrams)

### 7.1 Add a student (CREATE)

```mermaid
sequenceDiagram
    actor User
    participant View as StudentView
    participant Ctrl as StudentController
    participant DAO as StudentDAO
    participant DB as MySQL

    User->>View: chooses 1
    View-->>Ctrl: showMenu() returns 1
    Ctrl->>View: readStudentDetails()
    User->>View: types name, email, age, course
    View-->>Ctrl: new Student(name, email, age, course)
    Ctrl->>Ctrl: validate (name/email not empty, age > 0)
    Ctrl->>DAO: addStudent(student)
    DAO->>DB: INSERT INTO students ... VALUES (?,?,?,?)
    DB-->>DAO: 1 row affected
    DAO-->>Ctrl: true
    Ctrl->>View: showMessage("Student added successfully.")
    View-->>User: prints message
```

### 7.2 View all students (READ)

```mermaid
sequenceDiagram
    actor User
    participant View as StudentView
    participant Ctrl as StudentController
    participant DAO as StudentDAO
    participant DB as MySQL

    User->>View: chooses 2
    View-->>Ctrl: 2
    Ctrl->>DAO: getAllStudents()
    DAO->>DB: SELECT * FROM students
    DB-->>DAO: ResultSet (rows)
    loop while rs.next()
        DAO->>DAO: new Student(rs.getInt("id"), ...) and list.add()
    end
    DAO-->>Ctrl: List<Student>
    Ctrl->>View: showStudents(list)
    View-->>User: prints table
```

### 7.3 Update a student (UPDATE)

```mermaid
sequenceDiagram
    actor User
    participant View as StudentView
    participant Ctrl as StudentController
    participant DAO as StudentDAO
    participant DB as MySQL

    User->>View: chooses 4, types id
    View-->>Ctrl: id
    Ctrl->>DAO: getStudentById(id)
    DAO->>DB: SELECT * FROM students WHERE id = ?
    DB-->>DAO: row or empty
    alt not found
        DAO-->>Ctrl: null
        Ctrl->>View: showMessage("No student found")
    else found
        DAO-->>Ctrl: Student
        Ctrl->>View: readStudentDetails()
        View-->>Ctrl: new values
        Ctrl->>DAO: updateStudent(student with id)
        DAO->>DB: UPDATE students SET ... WHERE id = ?
        DB-->>DAO: 1 row affected
        DAO-->>Ctrl: true
        Ctrl->>View: showMessage("Student updated successfully.")
    end
```

Delete works like Update but with one `DELETE ... WHERE id = ?` call;
if `executeUpdate()` returns 0, no row had that id.

---

## 8. How to run

1. **Start MySQL** (Mac/Homebrew): `brew services start mysql`
2. **Create the table:** `mysql -u root < schema.sql` (add `-p` only if your root user has a password)
3. **Check the login** in `src/dao/DBConnection.java` (`USER`, `PASSWORD`). Root has no password here, so `PASSWORD = ""`.
4. **Download the MySQL JDBC driver** (`mysql-connector-j-<version>.jar`) from
   dev.mysql.com → Connector/J → "Platform Independent", and copy the jar into `lib/`.
5. **Compile** (from `01_mvc_crud_student/`):
   ```bash
   javac -d out src/Main.java src/model/*.java src/dao/*.java src/controller/*.java src/view/*.java
   ```
6. **Run:**
   ```bash
   java -cp "out:lib/*" Main
   ```
   (On Windows use `;` instead of `:` → `java -cp "out;lib/*" Main`)

Sample session:

```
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
Student added successfully.

Enter choice: 2
ID    NAME                 EMAIL                     AGE   COURSE
1     Arun                 arun@mail.com             21    CSE
```

---

## 9. Java syntax cheat-sheet used in this project

| Syntax | Where | Meaning |
|--------|-------|---------|
| `package model;` | top of each file | folder/namespace of the class |
| `import java.util.List;` | top | use a class from another package |
| `private / public` | fields, methods | access modifiers (encapsulation) |
| `static` | `DBConnection.getConnection()` | belongs to the class, no object needed |
| `final` | URL, USER, PASSWORD | constant |
| `this.x = x` | constructors/setters | field vs parameter |
| `new Student(...)` | everywhere | create an object |
| `List<Student> list = new ArrayList<Student>();` | DAO | generic list (dynamic array) |
| `for (Student s : list)` | View | enhanced for loop |
| `while (rs.next())` | DAO | loop over DB rows |
| `switch / case / break / default` | Controller | menu handling |
| `try / catch / finally` | DAO, View | error handling + cleanup |
| `throws SQLException` | DBConnection | pass checked exception to caller |
| `@Override` | `toString()` | overriding a parent method |
| `Integer.parseInt(s)` | View | String → int |
| `String.isEmpty()`, `trim()` | Controller/View | string checks |

---

## 10. Interview questions you should be ready for

1. **What is MVC? Why use it?** → Section 2.
2. **Where is the business logic?** → Controller (validation). DAO only does DB work.
3. **What is DAO and why separate it?** → All SQL in one class; change DB without touching the rest.
4. **Statement vs PreparedStatement?** → PreparedStatement: `?` placeholders, safe from SQL injection, precompiled.
5. **executeQuery vs executeUpdate vs execute?** → SELECT → `ResultSet`; INSERT/UPDATE/DELETE → `int`; `execute()` → `boolean` (any SQL).
6. **What is a ResultSet? What does `next()` do?** → Cursor over rows; moves to next row, returns false at end.
7. **Why close connections? What happens if you don't?** → DB has limited connections; leaking them → "Too many connections" error.
8. **What is SQL injection?** → User input like `1 OR 1=1` changing the SQL meaning. PreparedStatement stops it.
9. **What happens if two students have the same email?** → `UNIQUE` constraint → `SQLException` → caught → "Could not add student".
10. **Checked vs unchecked exceptions?** → `SQLException` is checked (must catch/declare); `NumberFormatException` is unchecked.
11. **How would you make this a web app?** → Replace `StudentView` with Servlets/JSP or REST (Spring Boot `@RestController`). Model + DAO stay.
12. **How would you improve it?**
    - try-with-resources for auto-closing
    - a `StudentService` layer between Controller and DAO
    - connection pooling (HikariCP) instead of opening a new connection each time
    - a `StudentDAO` **interface** + `StudentDAOImpl` class (program to interface)
    - read DB password from a config file / environment variable instead of hard-coding
    - search by name, pagination (`LIMIT ? OFFSET ?`)

---

## 11. 60-second explanation (say this in the interview)

> "I built a Student Management system in Java using MVC and MySQL with JDBC.
> **Student** is my model – a POJO with private fields and getters/setters.
> **StudentDAO** has all the SQL: add, get all, get by id, update and delete, using
> **PreparedStatement** to avoid SQL injection, and it maps each `ResultSet` row into a Student object.
> **DBConnection** gives the JDBC connection from one place.
> **StudentView** handles all input with Scanner and output with printf.
> **StudentController** sits in the middle – it takes the menu choice from the view, validates
> input, calls the DAO, and sends the result back to the view.
> Because the layers are separate, I could replace the console view with a web front-end
> or change the database without touching the other classes."
