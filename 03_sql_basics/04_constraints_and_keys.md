# 04 – Constraints and Keys

**Constraint** = a rule on a column/table that the DB enforces so bad data cannot get in.

## 1. The constraints

| Constraint | Rule | Example |
|---|---|---|
| `NOT NULL` | Value required | `name VARCHAR(50) NOT NULL` |
| `UNIQUE` | No duplicates (NULL allowed, many NULLs allowed in MySQL) | `email VARCHAR(100) UNIQUE` |
| `PRIMARY KEY` | UNIQUE + NOT NULL, **one per table** | `emp_id INT PRIMARY KEY` |
| `FOREIGN KEY` | Value must exist in another table's key | `FOREIGN KEY (dept_id) REFERENCES departments(dept_id)` |
| `CHECK` | Condition must be true (MySQL 8.0.16+) | `CHECK (salary > 0)` |
| `DEFAULT` | Value used when none given | `status VARCHAR(10) DEFAULT 'ACTIVE'` |
| `AUTO_INCREMENT` | DB generates 1, 2, 3… | `id INT AUTO_INCREMENT PRIMARY KEY` |

### Column-level vs table-level
```sql
CREATE TABLE orders (
    order_id    INT PRIMARY KEY,                        -- column level
    customer_id INT NOT NULL,
    amount      DECIMAL(10,2),
    status      VARCHAR(10) DEFAULT 'NEW',
    CONSTRAINT chk_amount CHECK (amount >= 0),          -- table level (named)
    CONSTRAINT fk_customer FOREIGN KEY (customer_id)
        REFERENCES customers(customer_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);
```
Use table-level when the constraint involves **multiple columns** (composite keys) or you want to **name** it.

## 2. All kinds of keys

```mermaid
flowchart TD
    SK[Super Key<br/>any set of columns that is unique] --> CK[Candidate Key<br/>minimal super key]
    CK --> PK[Primary Key<br/>the chosen candidate key]
    CK --> AK[Alternate Key<br/>candidate keys not chosen]
```

Take this `students` table:

<div class="io">
<div>

**`students`**

| roll_no | email | aadhaar | name | dept |
|---|---|---|---|---|
| 1 | arun@mail.com | 1111 | Arun | CSE |
| 2 | priya@mail.com | 2222 | Priya | CSE |
| 3 | arun.k@mail.com | 3333 | Arun | ECE |

</div>
</div>

`name` repeats (Arun) and `dept` repeats (CSE), so they cannot be keys. `roll_no`, `email` and `aadhaar` never repeat.

| Key | Definition | Example |
|---|---|---|
| **Super key** | Any set of columns that uniquely identifies a row | `{roll_no}`, `{roll_no, name}`, `{email}`, `{email, dept}` |
| **Candidate key** | A *minimal* super key (remove any column → not unique) | `{roll_no}`, `{email}`, `{aadhaar}` |
| **Primary key** | The candidate key you pick. Unique + not null, one per table | `roll_no` |
| **Alternate key** | Candidate keys you did not pick | `email`, `aadhaar` (make them UNIQUE) |
| **Composite key** | A key made of 2+ columns | `(emp_id, project_id)` in `emp_projects` |
| **Foreign key** | Column that refers to a PK/unique key in another (or same) table | `employees.dept_id → departments.dept_id` |
| **Unique key** | UNIQUE constraint; allows NULL | `email` |
| **Surrogate key** | Artificial key with no business meaning | `AUTO_INCREMENT id`, UUID |
| **Natural key** | Real-world unique value | Aadhaar, PAN, email |

### PRIMARY KEY vs UNIQUE KEY
| | Primary key | Unique key |
|---|---|---|
| NULL allowed | No | Yes |
| How many per table | 1 | Many |
| Index | Clustered (InnoDB stores rows in PK order) | Non-clustered (secondary) |
| Purpose | Identify a row | Prevent duplicates |

## 3. Foreign keys and referential integrity

```mermaid
erDiagram
    DEPARTMENTS ||--o{ EMPLOYEES : "dept_id"
```

- **Parent table** = `departments` (has the PK). **Child table** = `employees` (has the FK).
- You cannot insert an employee with `dept_id = 99` if department 99 does not exist.
- You cannot delete a department that still has employees … unless you set an action:

| Option | When parent row is deleted/updated |
|---|---|
| `RESTRICT` / `NO ACTION` (default) | Error – not allowed |
| `CASCADE` | Child rows deleted/updated too |
| `SET NULL` | Child FK becomes NULL |
| `SET DEFAULT` | Child FK becomes default (not supported by InnoDB) |

### What each option does

Start with these two small tables, then run `DELETE FROM departments WHERE dept_id = 2;`

<div class="io">
<div>

**Parent: `departments`**

| dept_id | dept_name |
|---|---|
| 1 | Engineering |
| 2 | Sales |

</div>
<div>

**Child: `employees`**

| emp_id | name | dept_id |
|---|---|---|
| 1 | Arun | 1 |
| 5 | Rahul | 2 |
| 6 | Sneha | 2 |

</div>
</div>

The child table afterwards:

<div class="io">
<div>

**`RESTRICT`**: error 1451, nothing is deleted

| emp_id | name | dept_id |
|---|---|---|
| 1 | Arun | 1 |
| 5 | Rahul | 2 |
| 6 | Sneha | 2 |

</div>
<div>

**`ON DELETE CASCADE`**: Rahul and Sneha are deleted too

| emp_id | name | dept_id |
|---|---|---|
| 1 | Arun | 1 |

</div>
<div>

**`ON DELETE SET NULL`**: they stay, without a department

| emp_id | name | dept_id |
|---|---|---|
| 1 | Arun | 1 |
| 5 | Rahul | NULL |
| 6 | Sneha | NULL |

</div>
</div>

```sql
-- try in sample DB:
INSERT INTO employees (name, email, salary, hire_date, dept_id)
VALUES ('Test', 't@company.com', 1000, '2024-01-01', 99);
-- ERROR 1452: Cannot add or update a child row: a foreign key constraint fails
```

### Self-referencing FK
`employees.manager_id → employees.emp_id` (a manager is also an employee).

## 4. Relationships

| Relationship | Example | How to build |
|---|---|---|
| One-to-One | Person ↔ Passport | FK + UNIQUE on child, or same PK |
| One-to-Many | Department → Employees | FK on the "many" side (`employees.dept_id`) |
| Many-to-Many | Employees ↔ Projects | **Junction table** `emp_projects(emp_id, project_id)` with composite PK |

## 5. Managing constraints
```sql
SHOW CREATE TABLE employees;                    -- see all constraints
ALTER TABLE employees DROP FOREIGN KEY employees_ibfk_1;
ALTER TABLE employees DROP PRIMARY KEY;
ALTER TABLE employees DROP CHECK chk_salary;
SET FOREIGN_KEY_CHECKS = 0;                     -- disable FK checks (bulk load), set 1 after
```

## Quick questions
1. **Can a table have no primary key?** Yes, but bad practice; InnoDB then creates a hidden one.
2. **Can a primary key have two columns?** Yes – composite primary key.
3. **Can a foreign key be NULL?** Yes (e.g. Anitha has no department).
4. **Can a foreign key refer to a UNIQUE column instead of PK?** Yes.
5. **Difference between candidate and super key?** Candidate is a *minimal* super key.
6. **What is referential integrity?** Every FK value must match an existing parent key (or be NULL).
