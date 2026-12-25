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
| **Delete** | The only student of a course leaves → course info lost |
| Redundancy | "DBMS / Ravi / 98400" repeated |

### See each anomaly in the table

**Update anomaly.** Ravi's phone changes to 99999, but only one row is updated. Now Ravi has two numbers:

<div class="io">
<div>

**Before**

| student_id | course_id | prof_name | prof_phone |
|---|---|---|---|
| 1 | C1 | Ravi | 98400 |
| 1 | C2 | Lakshmi | 98411 |
| 2 | C1 | Ravi | 98400 |

</div>
<div>

**After** (wrong)

| student_id | course_id | prof_name | prof_phone |
|---|---|---|---|
| 1 | C1 | Ravi | **99999** |
| 1 | C2 | Lakshmi | 98411 |
| 2 | C1 | Ravi | **98400** |

</div>
</div>

**Delete anomaly.** Arun drops Java. He was its only student, so the course and Lakshmi's phone disappear too:

<div class="io">
<div>

**Before**

| student_id | course_id | course_name | prof_name | prof_phone |
|---|---|---|---|---|
| 1 | C1 | DBMS | Ravi | 98400 |
| 1 | C2 | Java | Lakshmi | 98411 |
| 2 | C1 | DBMS | Ravi | 98400 |

</div>
<div>

**After** (course C2 is lost)

| student_id | course_id | course_name | prof_name | prof_phone |
|---|---|---|---|---|
| 1 | C1 | DBMS | Ravi | 98400 |
| 2 | C1 | DBMS | Ravi | 98400 |

</div>
</div>

**Insert anomaly.** A new course C3 has no students yet. `student_id` is part of the key and cannot be NULL, so the row is refused:

<div class="io">
<div>

**Row we want to add** (not allowed)

| student_id | student_name | course_id | course_name | prof_name | prof_phone |
|---|---|---|---|---|---|
| NULL | NULL | C3 | Python | Kumar | 98422 |

</div>
</div>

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

How to find keys with **Armstrong's axioms and closure**: [Functional dependencies and closure](03b_functional_dependencies_and_closure.md).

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
| **5NF** | 4NF + no join dependency (cannot be split into smaller tables any more) | rarely asked |

> "Every non-key attribute must depend on **the key** (1NF), **the whole key** (2NF), and **nothing but the key** (3NF), so help me Codd."

## 4. Worked example: one table, step by step

We start with one messy table of shop orders and apply one rule at a time.
Each step shows the table **before** and **after**.

### Step 0: Unnormalized (UNF)

<div class="io">
<div>

**`orders`**

| order_id | customer | city | items (name, price, qty) |
|---|---|---|---|
| 1 | Arun | Chennai | Pen 10 x5, Book 50 x2 |
| 2 | Priya | Mumbai | Book 50 x1 |
| 3 | Arun | Chennai | Bag 800 x1 |

</div>
</div>

**Problem:** one cell holds a list. You cannot easily ask "who bought a Book?" or add up quantities.

### Step 1: 1NF – one value in each cell

**Rule:** no lists in a cell. Give each item its own row.

<div class="io">
<div>

**Before (UNF)**

| order_id | customer | city | items (name, price, qty) |
|---|---|---|---|
| 1 | Arun | Chennai | Pen 10 x5, Book 50 x2 |
| 2 | Priya | Mumbai | Book 50 x1 |
| 3 | Arun | Chennai | Bag 800 x1 |

</div>
<div>

**After (1NF)**

| order_id | customer | city | item | price | qty |
|---|---|---|---|---|---|
| 1 | Arun | Chennai | Pen | 10 | 5 |
| 1 | Arun | Chennai | Book | 50 | 2 |
| 2 | Priya | Mumbai | Book | 50 | 1 |
| 3 | Arun | Chennai | Bag | 800 | 1 |

</div>
</div>

**Key** = (`order_id`, `item`), because `order_id` alone now repeats.

**Still wrong:** "Arun, Chennai" is stored 3 times, and the price of a Book is stored 2 times.

### Step 2: 2NF – no partial dependency

**Rule:** every non-key column must depend on the **whole** key (`order_id` + `item`), not on a part of it.

| Column | Depends on | Whole key? | Goes to |
|---|---|---|---|
| customer, city | `order_id` only | ❌ part of the key | `orders` |
| price | `item` only | ❌ part of the key | `items` |
| qty | `order_id` + `item` | ✅ | `order_items` |

**Before (1NF)**

<div class="io">
<div>

**`orders`**

| order_id | customer | city | item | price | qty |
|---|---|---|---|---|---|
| 1 | Arun | Chennai | Pen | 10 | 5 |
| 1 | Arun | Chennai | Book | 50 | 2 |
| 2 | Priya | Mumbai | Book | 50 | 1 |
| 3 | Arun | Chennai | Bag | 800 | 1 |

</div>
</div>

**After (2NF): 3 tables**

<div class="io">
<div>

**`orders`** (key: order_id)

| order_id | customer | city |
|---|---|---|
| 1 | Arun | Chennai |
| 2 | Priya | Mumbai |
| 3 | Arun | Chennai |

</div>
<div>

**`items`** (key: item)

| item | price |
|---|---|
| Pen | 10 |
| Book | 50 |
| Bag | 800 |

</div>
<div>

**`order_items`** (key: order_id + item)

| order_id | item | qty |
|---|---|---|
| 1 | Pen | 5 |
| 1 | Book | 2 |
| 2 | Book | 1 |
| 3 | Bag | 1 |

</div>
</div>

**Fixed:** the price of a Book is now in one row. **Still wrong:** "Arun, Chennai" is still stored 2 times in `orders`.

### Step 3: 3NF – no transitive dependency

**Rule:** a non-key column must not depend on another non-key column.
Here `order_id → customer → city`: the city belongs to the **customer**, not to the order.

<div class="io">
<div>

**Before (2NF): `orders`**

| order_id | customer | city |
|---|---|---|
| 1 | Arun | Chennai |
| 2 | Priya | Mumbai |
| 3 | Arun | Chennai |

</div>
<div>

**After (3NF): `customers`**

| customer_id | name | city |
|---|---|---|
| 1 | Arun | Chennai |
| 2 | Priya | Mumbai |

</div>
<div>

**After (3NF): `orders`**

| order_id | customer_id |
|---|---|
| 1 | 1 |
| 2 | 2 |
| 3 | 1 |

</div>
</div>

**Fixed:** if Arun moves to Madurai, only **one** row changes:

<div class="io">
<div>

**`customers` before**

| customer_id | name | city |
|---|---|---|
| 1 | Arun | Chennai |
| 2 | Priya | Mumbai |

</div>
<div>

**`customers` after**

| customer_id | name | city |
|---|---|---|
| 1 | Arun | Madurai |
| 2 | Priya | Mumbai |

</div>
</div>

### The final tables (3NF)

`items` also gets a number as its key, so an item can be renamed without touching the orders.

<div class="io">
<div>

**`customers`**

| customer_id | name | city |
|---|---|---|
| 1 | Arun | Chennai |
| 2 | Priya | Mumbai |

</div>
<div>

**`orders`**

| order_id | customer_id |
|---|---|
| 1 | 1 |
| 2 | 2 |
| 3 | 1 |

</div>
<div>

**`items`**

| item_id | name | price |
|---|---|---|
| 1 | Pen | 10 |
| 2 | Book | 50 |
| 3 | Bag | 800 |

</div>
<div>

**`order_items`**

| order_id | item_id | qty |
|---|---|---|
| 1 | 1 | 5 |
| 1 | 2 | 2 |
| 2 | 2 | 1 |
| 3 | 3 | 1 |

</div>
</div>

```mermaid
erDiagram
    CUSTOMERS ||--o{ ORDERS : places
    ORDERS ||--|{ ORDER_ITEMS : contains
    ITEMS ||--o{ ORDER_ITEMS : "appears in"
```

### Nothing is lost: a JOIN gives the 1NF table back

```sql
SELECT o.order_id, c.name AS customer, c.city, i.name AS item, i.price, oi.qty
FROM orders o
JOIN customers   c  ON c.customer_id = o.customer_id
JOIN order_items oi ON oi.order_id   = o.order_id
JOIN items       i  ON i.item_id     = oi.item_id
ORDER BY o.order_id, i.item_id;
```

**Output** – 4 rows

| order_id | customer | city | item | price | qty |
|---|---|---|---|---|---|
| 1 | Arun | Chennai | Pen | 10 | 5 |
| 1 | Arun | Chennai | Book | 50 | 2 |
| 2 | Priya | Mumbai | Book | 50 | 1 |
| 3 | Arun | Chennai | Bag | 800 | 1 |

### All steps on one page

| Step | What we removed | Tables now |
|---|---|---|
| UNF → 1NF | Lists in a cell | `orders` (1 table, 4 rows) |
| 1NF → 2NF | Columns that depend on part of the key | `orders`, `items`, `order_items` |
| 2NF → 3NF | Columns that depend on another non-key column | `customers`, `orders`, `items`, `order_items` |

### BCNF: every determinant is a key

**Rule:** if `X → Y`, then X must be a super key.
A student has one teacher for each subject, and each teacher teaches only one subject: `teacher → subject`.

<div class="io">
<div>

**Before: `teaching`** (key: student + subject)

| student | subject | teacher |
|---|---|---|
| Arun | DBMS | Ravi |
| Priya | DBMS | Ravi |
| Arun | Java | Lakshmi |
| Divya | DBMS | Kumar |

</div>
</div>

**Problem:** "Ravi teaches DBMS" is stored 2 times. `teacher` decides `subject`, but `teacher` is not a key.
(The table is still in 3NF, because `subject` is part of a key.)

<div class="io">
<div>

**After: `teacher_subject`** (key: teacher)

| teacher | subject |
|---|---|
| Ravi | DBMS |
| Lakshmi | Java |
| Kumar | DBMS |

</div>
<div>

**After: `student_teacher`** (key: student + teacher)

| student | teacher |
|---|---|
| Arun | Ravi |
| Priya | Ravi |
| Arun | Lakshmi |
| Divya | Kumar |

</div>
</div>

**Trade-off:** the database can no longer enforce "one teacher per subject for each student" with a simple key. That is why many designs stop at 3NF.

### 4NF: no independent lists in one table

**Rule:** do not keep two unrelated lists about the same thing in one table.
This is called a **multivalued dependency (MVD)**, written `emp →→ skill`: one employee has a **set** of skills, and that set does not depend on any other column.

Arun knows 2 skills and speaks 2 languages. The two lists have nothing to do with each other, so every combination must be stored:

<div class="io">
<div>

**Before: `employee`** (2 x 2 = 4 rows)

| emp | skill | language |
|---|---|---|
| Arun | Java | Tamil |
| Arun | Java | English |
| Arun | SQL | Tamil |
| Arun | SQL | English |

</div>
<div>

**After: `emp_skill`**

| emp | skill |
|---|---|
| Arun | Java |
| Arun | SQL |

</div>
<div>

**After: `emp_language`**

| emp | language |
|---|---|
| Arun | Tamil |
| Arun | English |

</div>
</div>

**Fixed:** a new skill needs 1 new row. Before, it needed 2 (one for each language).

| | Functional dependency `A → B` | Multivalued dependency `A →→ B` |
|---|---|---|
| One A gives | Exactly **one** B | A **set** of B values |
| Example | `emp → salary` | `emp →→ skill` |
| Fixed in | 2NF, 3NF, BCNF | 4NF |

### 5NF: no join dependency

**Rule:** a table is in 5NF if you cannot split it further without losing information. A **join dependency** means the table is exactly the join of three or more smaller tables.

A supplier sells for a company. The business rule is: **if** a supplier works with a company, **and** the company makes a product, **and** the supplier sells that kind of product, **then** the supplier sells that company's product.

<div class="io">
<div>

**Before: `supply`**

| supplier | company | product |
|---|---|---|
| Ravi | Dell | Laptop |
| Ravi | Dell | Mouse |
| Ravi | HP | Laptop |
| Kumar | Dell | Laptop |

</div>
</div>

Because of that rule, the table can be rebuilt from three smaller ones:

<div class="io">
<div>

**`supplier_company`**

| supplier | company |
|---|---|
| Ravi | Dell |
| Ravi | HP |
| Kumar | Dell |

</div>
<div>

**`company_product`**

| company | product |
|---|---|
| Dell | Laptop |
| Dell | Mouse |
| HP | Laptop |

</div>
<div>

**`supplier_product`**

| supplier | product |
|---|---|
| Ravi | Laptop |
| Ravi | Mouse |
| Kumar | Laptop |

</div>
</div>

**Why three tables and not two?** Join only the first two, and a false row appears: **Kumar, Dell, Mouse** (Kumar doesn't sell mice). The third table removes it, and we get exactly the 4 original rows.

If the business does **not** have that rule, keep the single table. It is already in 5NF.

| | 4NF | 5NF |
|---|---|---|
| Problem | Two independent lists in one table | A three-way rule stored as repeated rows |
| Split into | 2 tables | 3 or more tables |
| In real work | Sometimes | Very rare |

## 5. Denormalization
Deliberately adding redundancy to make **reads faster** (fewer joins).
- Examples: storing `order_total` in orders, `comment_count` on posts, copying `customer_name` into invoices (a snapshot), reporting/data-warehouse tables (star schema).
- Cost: more storage, update anomalies → must keep copies in sync (triggers, app code, batch jobs).

### Example: storing the order total

<div class="io">
<div>

**Normalized: `orders`**

| order_id | customer_id |
|---|---|
| 1 | 1 |
| 2 | 2 |
| 3 | 1 |

</div>
<div>

**Denormalized: `orders`**

| order_id | customer_id | customer_name | order_total |
|---|---|---|---|
| 1 | 1 | Arun | 150 |
| 2 | 2 | Priya | 50 |
| 3 | 1 | Arun | 800 |

</div>
</div>

The total of order 1 is 5 x 10 + 2 x 50 = 150. The order list page can now read one table with no joins,
but every change to `order_items` must also update `order_total`.

| | Normalization | Denormalization |
|---|---|---|
| Goal | Integrity, no redundancy | Read speed |
| Joins | More | Fewer |
| Writes | Faster/simpler | Slower (update copies) |
| Used in | OLTP (banking, orders) | OLAP, reports, read-heavy systems |

## Scenario
**"Our orders table has customer name, phone, product name and price in every row. A customer changed the phone number, and now half of the old orders show the old number. What went wrong, and how do you fix it?"**

- **What went wrong:** an **update anomaly**. The phone depends on the customer, not on the order (`order_id → customer_id → phone`), so the table breaks 3NF.
- **Fix:** move customers and products to their own tables, and keep only `customer_id` and `product_id` in the order tables.
- **A careful point that impresses:** keep the **price at the time of the order** in `order_items`. It is not a duplicate. The current price can change, but an old bill must not.
- **How to move safely:** create the new tables, copy the distinct rows, check for customers with two phone numbers, switch the code, then drop the old columns.

## Say this in the interview
> "Normalization splits tables so that each fact is stored once. In 1NF every cell has one value. In 2NF every column depends on the whole key. In 3NF no column depends on another non-key column. BCNF is stricter: whatever decides something must be a key. 4NF removes independent lists and 5NF removes join dependencies, but in real projects I stop at 3NF or BCNF, and denormalize only when a read is too slow."

## Questions
1. **What is normalization? Why?** Organising tables to remove redundancy and insert/update/delete anomalies.
2. **2NF vs 3NF?** 2NF removes partial dependencies on a composite key; 3NF removes transitive dependencies between non-key columns.
3. **3NF vs BCNF?** BCNF requires every determinant to be a super key; 3NF allows it if the dependent is a prime attribute.
4. **If a table has a single-column PK, is it automatically in 2NF?** Yes (if in 1NF) – partial dependency needs a composite key.
5. **Is a comma-separated list in a column OK?** No – violates 1NF; use a child table.
6. **When would you denormalize?** Read-heavy dashboards, expensive joins on hot paths, analytics – with a plan to keep data in sync.
7. **How far do you normalize in practice?** Usually 3NF/BCNF, then selectively denormalize for performance.
8. **What is a multivalued dependency?** One A gives a set of B values that doesn't depend on the other columns. 4NF removes it.
9. **4NF vs 5NF?** 4NF removes independent lists by splitting into two tables. 5NF removes join dependencies, which need three or more.
10. **What is a join dependency?** The table equals the join of several smaller tables.
