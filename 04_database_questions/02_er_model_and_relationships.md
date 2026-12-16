# 02 – ER Model and Relationships

**ER (Entity-Relationship) diagram** = the drawing you make **before** creating tables.

## 1. Building blocks
| Term | Meaning | Example |
|---|---|---|
| **Entity** | A thing we store data about | Student, Course |
| **Entity set** | All entities of that type | All students |
| **Attribute** | Property of an entity | name, dob |
| **Relationship** | Association between entities | Student *enrolls in* Course |
| **Weak entity** | Cannot exist without another entity; no own full key | `OrderItem` depends on `Order`, `Dependent` depends on `Employee` |

### Attribute types
| Type | Example |
|---|---|
| Simple | age |
| Composite | name → first, last; address → street, city, pin |
| Single-valued | dob |
| Multi-valued | phone numbers (→ separate table) |
| Derived | age (from dob) – don't store, compute |
| Key attribute | roll_no |

## 2. Cardinality
| Type | Example | Table design |
|---|---|---|
| 1 : 1 | Person – Passport | FK with UNIQUE in either table (or merge tables) |
| 1 : N | Department – Employees | FK on the **N** side |
| M : N | Students – Courses | **Junction table** with two FKs |

**Participation**: *total* (every employee **must** belong to a department → FK NOT NULL) vs *partial* (a department may have no employees).

## 3. Example: College ER

```mermaid
erDiagram
    DEPARTMENT ||--o{ STUDENT : has
    DEPARTMENT ||--o{ PROFESSOR : employs
    STUDENT }o--o{ COURSE : enrolls
    PROFESSOR ||--o{ COURSE : teaches
    STUDENT ||--|| ID_CARD : owns

    DEPARTMENT { int dept_id PK  string name }
    STUDENT { int student_id PK  string name  date dob  int dept_id FK }
    PROFESSOR { int prof_id PK  string name  int dept_id FK }
    COURSE { int course_id PK  string title  int credits  int prof_id FK }
    ID_CARD { int card_id PK  int student_id FK  date valid_till }
```
Crow's-foot: `||` exactly one · `o|` zero or one · `|{` one or more · `o{` zero or more.

### ER → tables
```sql
CREATE TABLE department (dept_id INT PRIMARY KEY, name VARCHAR(50));
CREATE TABLE student (
    student_id INT PRIMARY KEY, name VARCHAR(50), dob DATE,
    dept_id INT NOT NULL, FOREIGN KEY (dept_id) REFERENCES department(dept_id)   -- 1:N
);
CREATE TABLE course (course_id INT PRIMARY KEY, title VARCHAR(100), credits INT, prof_id INT);
CREATE TABLE enrollment (                                     -- M:N junction table
    student_id INT, course_id INT, grade CHAR(2), enrolled_on DATE,
    PRIMARY KEY (student_id, course_id),
    FOREIGN KEY (student_id) REFERENCES student(student_id),
    FOREIGN KEY (course_id)  REFERENCES course(course_id)
);
CREATE TABLE id_card (                                        -- 1:1
    card_id INT PRIMARY KEY, student_id INT UNIQUE NOT NULL, valid_till DATE,
    FOREIGN KEY (student_id) REFERENCES student(student_id)
);
CREATE TABLE student_phone (                                  -- multi-valued attribute
    student_id INT, phone VARCHAR(15), PRIMARY KEY (student_id, phone)
);
```

**Rules for converting**
1. Strong entity → table, key → PK.
2. Composite attribute → separate columns.
3. Multi-valued attribute → new table (entity key + value).
4. 1:N → FK on the N side.
5. M:N → junction table, composite PK; relationship attributes (grade) go here.
6. 1:1 → FK + UNIQUE on one side.
7. Weak entity → table with PK = owner key + partial key.

## 4. Extended ER
- **Generalization** (bottom-up): Car, Bike → Vehicle.
- **Specialization** (top-down): Employee → Engineer, Manager.
- **Aggregation**: treat a relationship as an entity (e.g. "Employee works on Project" is *monitored by* Manager).

Inheritance to tables (3 options):
| Option | Pros | Cons |
|---|---|---|
| One table for all (with `type` column) | Simple, fast | Many NULL columns |
| Table per subclass (+ parent table) | Normalised | Joins needed |
| Table per concrete class | No joins | Duplicate columns, hard to query all |

## Questions
1. **What is a weak entity?** Depends on a strong entity for identification (e.g. order items).
2. **How do you implement M:N?** Junction table with both FKs as composite PK.
3. **Where does the FK go in 1:N?** On the many side.
4. **How do you store multiple phone numbers?** Separate table – never comma-separated values (violates 1NF).
5. **Should age be stored?** No – derived from dob; it changes every year.
