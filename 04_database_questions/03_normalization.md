# 03 – Normalization

**Normalization** = splitting tables to **remove redundancy** and **avoid anomalies**.

## 1. Why? – the anomalies
One big table:

| student_id | student_name | course_id | course_name | prof_name | prof_phone |
|---|---|---|---|---|---|
| 1 | Arun | C1 | DBMS | Ravi | 98400 |
| 1 | Arun | C2 | Java | Lakshmi | 98411 |
| 2 | Priya | C1 | DBMS | Ravi | 98400 |

| Anomaly | Example |
|---|---|
| **Insert** | Cannot add a new course until a student joins it |
| **Update** | Ravi's phone changes → must update many rows; miss one = inconsistent |
| **Delete** | Delete Priya (only student of a course) → course info lost |
| Redundancy | "DBMS / Ravi / 98400" repeated |

## 2. Functional dependency (FD)
`A → B` : if you know A, you know exactly one B.
- `student_id → student_name`
- `course_id → course_name, prof_name`
- `prof_name → prof_phone`

| Kind | Meaning |
|---|---|
| Trivial | `{A,B} → A` |
| **Partial** | non-key column depends on **part** of a composite key |
| **Transitive** | `A → B → C` (non-key depends on another non-key) |

**Prime attribute** = part of some candidate key.

## 3. Normal forms

```mermaid
flowchart LR
    U[Unnormalized] --> N1[1NF<br/>atomic values] --> N2[2NF<br/>no partial dependency] --> N3[3NF<br/>no transitive dependency] --> BC[BCNF<br/>every determinant is a candidate key] --> N4[4NF<br/>no multi-valued dependency] --> N5[5NF<br/>no join dependency]
```

| NF | Rule | Remember |
|---|---|---|
| **1NF** | Each cell has one atomic value; no repeating groups; each row unique | "No lists in a cell" |
| **2NF** | 1NF + every non-key column depends on the **whole** key | "The whole key" |
| **3NF** | 2NF + no non-key column depends on another non-key column | "Nothing but the key" |
| **BCNF** | For every FD `X → Y`, X is a super key | Stricter 3NF |
| **4NF** | BCNF + no multi-valued dependencies | |
| **5NF** | No join dependency | rarely asked |

> "Every non-key attribute must depend on **the key** (1NF), **the whole key** (2NF), and **nothing but the key** (3NF), so help me Codd."

## 4. Worked example

### Unnormalized
| order_id | customer | city | items |
|---|---|---|---|
| 1 | Arun | Chennai | Pen, Book |
| 2 | Priya | Mumbai | Book |

### 1NF – make values atomic
| order_id | customer | city | item | price |
|---|---|---|---|---|
| 1 | Arun | Chennai | Pen | 10 |
| 1 | Arun | Chennai | Book | 50 |
| 2 | Priya | Mumbai | Book | 50 |

Key = (order_id, item).

### 2NF – remove partial dependency
`order_id → customer, city` (part of key) and `item → price` (part of key).

**orders**(order_id PK, customer, city) · **items**(item PK, price) · **order_items**(order_id, item) PK both

### 3NF – remove transitive dependency
In `orders`: `order_id → customer → city` (city depends on the customer, not the order).

**customers**(customer_id PK, name, city) · **orders**(order_id PK, customer_id FK) · **items**(item_id PK, name, price) · **order_items**(order_id, item_id, qty)

```mermaid
erDiagram
    CUSTOMERS ||--o{ ORDERS : places
    ORDERS ||--|{ ORDER_ITEMS : contains
    ITEMS ||--o{ ORDER_ITEMS : "appears in"
```

### BCNF example
`teaching(student, subject, teacher)`; each teacher teaches one subject: `teacher → subject`.
Candidate key = (student, subject). `teacher` is not a super key → violates BCNF (but is 3NF since subject is prime).
Fix: `teacher_subject(teacher PK, subject)` + `student_teacher(student, teacher)`.

### 4NF example
`employee(emp, skill, language)` – skills and languages are independent → every combination must be stored.
Fix: `emp_skill(emp, skill)` + `emp_language(emp, language)`.

## 5. Denormalization
Deliberately adding redundancy to make **reads faster** (fewer joins).
- Examples: storing `order_total` in orders, `comment_count` on posts, copying `customer_name` into invoices (a snapshot), reporting/data-warehouse tables (star schema).
- Cost: more storage, update anomalies → must keep copies in sync (triggers, app code, batch jobs).

| | Normalization | Denormalization |
|---|---|---|
| Goal | Integrity, no redundancy | Read speed |
| Joins | More | Fewer |
| Writes | Faster/simpler | Slower (update copies) |
| Used in | OLTP (banking, orders) | OLAP, reports, read-heavy systems |

## Questions
1. **What is normalization? Why?** Organising tables to remove redundancy and insert/update/delete anomalies.
2. **2NF vs 3NF?** 2NF removes partial dependencies on a composite key; 3NF removes transitive dependencies between non-key columns.
3. **3NF vs BCNF?** BCNF requires every determinant to be a super key; 3NF allows it if the dependent is a prime attribute.
4. **If a table has a single-column PK, is it automatically in 2NF?** Yes (if in 1NF) – partial dependency needs a composite key.
5. **Is a comma-separated list in a column OK?** No – violates 1NF; use a child table.
6. **When would you denormalize?** Read-heavy dashboards, expensive joins on hot paths, analytics – with a plan to keep data in sync.
7. **How far do you normalize in practice?** Usually 3NF/BCNF, then selectively denormalize for performance.
