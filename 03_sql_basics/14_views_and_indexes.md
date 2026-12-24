# 14 – Views and Indexes

## Part A: Views

<div class="io">
<div>

**Input: `employees`**

| emp_id | name | email | gender | salary | hire_date | dept_id | manager_id |
|---|---|---|---|---|---|---|---|
| 1 | Arun | arun@company.com | M | 90000 | 2019-03-10 | 1 | NULL |
| 2 | Priya | priya@company.com | F | 75000 | 2020-07-01 | 1 | 1 |
| 3 | Karthik | karthik@company.com | M | 60000 | 2021-01-15 | 1 | 1 |
| 4 | Divya | divya@company.com | F | 60000 | 2022-05-20 | 1 | 2 |
| 5 | Rahul | rahul@company.com | M | 80000 | 2018-11-05 | 2 | NULL |
| 6 | Sneha | sneha@company.com | F | 55000 | 2021-09-12 | 2 | 5 |
| 7 | Vijay | vijay@company.com | M | 45000 | 2023-02-01 | 2 | 5 |
| 8 | Meena | meena@company.com | F | 70000 | 2017-06-18 | 3 | NULL |
| 9 | Suresh | suresh@company.com | M | 40000 | 2023-08-08 | 3 | 8 |
| 10 | Anitha | anitha@company.com | F | 50000 | 2024-01-10 | NULL | NULL |

</div>
<div>

**Input: `departments`**

| dept_id | dept_name | location |
|---|---|---|
| 1 | Engineering | Chennai |
| 2 | Sales | Mumbai |
| 3 | HR | Chennai |
| 4 | Support | Bangalore |

</div>
</div>

A **view** is a **saved SELECT query** that behaves like a virtual table. It stores no data (normally).

```sql
CREATE VIEW emp_details AS
SELECT e.emp_id, e.name, e.salary, d.dept_name, d.location
FROM employees e
LEFT JOIN departments d ON e.dept_id = d.dept_id;

SELECT * FROM emp_details WHERE location = 'Chennai';   -- use like a table
```

**Output** – 6 rows

| emp_id | name | salary | dept_name | location |
|---|---|---|---|---|
| 1 | Arun | 90000 | Engineering | Chennai |
| 2 | Priya | 75000 | Engineering | Chennai |
| 3 | Karthik | 60000 | Engineering | Chennai |
| 4 | Divya | 60000 | Engineering | Chennai |
| 8 | Meena | 70000 | HR | Chennai |
| 9 | Suresh | 40000 | HR | Chennai |

```sql
CREATE OR REPLACE VIEW emp_details AS ...;              -- change it
DROP VIEW emp_details;
SHOW FULL TABLES WHERE Table_type = 'VIEW';
```

### Why views?
| Reason | Example |
|---|---|
| **Simplicity** | Hide a 4-table join behind one name |
| **Security** | Give HR a view without the salary column |
| **Consistency** | Everyone uses the same business logic |
| **Backward compatibility** | Rename/split tables, keep the old view name working |

```sql
-- security example: hide salary
CREATE VIEW emp_public AS SELECT emp_id, name, email, dept_id FROM employees;
GRANT SELECT ON company.emp_public TO 'intern'@'localhost';
```

### Updatable views
You can `INSERT/UPDATE/DELETE` through a view **only if** it is simple: one table, no
`GROUP BY`, `DISTINCT`, aggregates, `UNION`, or subquery in SELECT.
```sql
CREATE VIEW eng_emps AS SELECT * FROM employees WHERE dept_id = 1 WITH CHECK OPTION;
UPDATE eng_emps SET salary = 92000 WHERE emp_id = 1;       -- works
-- WITH CHECK OPTION blocks changes that would move a row OUT of the view (e.g. setting dept_id = 2)
```

<div class="io">
<div>

**`eng_emps` before**

| emp_id | name | salary |
|---|---|---|
| 1 | Arun | 90000 |
| 2 | Priya | 75000 |
| 3 | Karthik | 60000 |
| 4 | Divya | 60000 |

</div>
<div>

**`eng_emps` after**

| emp_id | name | salary |
|---|---|---|
| 1 | Arun | 92000 |
| 2 | Priya | 75000 |
| 3 | Karthik | 60000 |
| 4 | Divya | 60000 |

</div>
</div>

### View vs Table vs Materialized view
| | Table | View | Materialized view |
|---|---|---|---|
| Stores data | Yes | No (query runs each time) | Yes (snapshot, refreshed) |
| Always fresh | Yes | Yes | No |
| Speed | Fast | As slow as the query | Fast |
| MySQL support | Yes | Yes | No (use a summary table + event); PostgreSQL/Oracle yes |

---

## Part B: Indexes

An **index** is a separate data structure (a **B+ tree** in MySQL InnoDB) that lets the DB find
rows **without scanning the whole table** – like the index at the back of a book.

```
Without index: check all 1,000,000 rows        → O(n)   "full table scan"
With index:    walk a tree 3–4 levels deep      → O(log n)
```

```mermaid
flowchart TD
    R["Root: 50000 | 70000"] --> A[40000 45000]
    R --> B[55000 60000]
    R --> C[75000 80000 90000]
    A --> LA[leaf → row pointers]
    B --> LB[leaf → row pointers]
    C --> LC[leaf → row pointers]
    LA <--> LB
    LB <--> LC
```
B+ tree: sorted, balanced, all data in **linked leaves** → fast `=`, `<`, `>`, `BETWEEN`, `ORDER BY`.

### Creating indexes
```sql
CREATE INDEX idx_salary ON employees(salary);
CREATE UNIQUE INDEX idx_email ON employees(email);
CREATE INDEX idx_dept_salary ON employees(dept_id, salary);   -- composite index
CREATE INDEX idx_name_prefix ON employees(name(5));            -- prefix index (long strings)
CREATE FULLTEXT INDEX idx_ft ON projects(project_name);        -- text search

SHOW INDEX FROM employees;
DROP INDEX idx_salary ON employees;
```
PRIMARY KEY and UNIQUE create indexes automatically. In InnoDB, FOREIGN KEY columns are also indexed automatically.

### Types of indexes
| Type | Meaning |
|---|---|
| **Clustered** | Table rows are physically stored in this order. Only **one** per table. InnoDB: the PRIMARY KEY. |
| **Non-clustered / secondary** | Separate structure holding key + pointer (PK value) to the row. Many allowed. |
| **Unique** | Also blocks duplicates |
| **Composite** | On multiple columns |
| **Covering** | Index contains **all** columns the query needs → no table lookup |
| **Full-text** | Word search (`MATCH ... AGAINST`) |
| **Hash** | Exact match only (MEMORY engine) |

### Composite index – leftmost prefix rule
Index on `(dept_id, salary)` works like a phone book sorted by (last name, first name):
| Query | Uses index? |
|---|---|
| `WHERE dept_id = 1` | ✅ |
| `WHERE dept_id = 1 AND salary > 50000` | ✅ |
| `WHERE salary > 50000` | ❌ (skips first column) |
| `ORDER BY dept_id, salary` | ✅ |

### When an index is NOT used
- Function on the column: `WHERE YEAR(hire_date) = 2021` → write `hire_date BETWEEN '2021-01-01' AND '2021-12-31'`
- Leading wildcard: `LIKE '%run'` (but `LIKE 'Ar%'` is fine)
- Type mismatch: `WHERE phone = 98765` when phone is VARCHAR
- `OR` across different columns (sometimes)
- Very low selectivity (e.g. gender) – optimizer prefers a full scan
- Composite index without the leftmost column

### Pros and cons
| Pros | Cons |
|---|---|
| Much faster SELECT, WHERE, JOIN, ORDER BY | Extra disk space |
| Enforce uniqueness | **Slower INSERT/UPDATE/DELETE** (index must be updated too) |
| | Too many indexes confuse the optimizer |

**Index:** columns in WHERE, JOIN ON, ORDER BY, GROUP BY, foreign keys, high selectivity.
**Don't index:** small tables, columns rarely searched, columns with few distinct values, write-heavy tables with no reads.

### EXPLAIN – see how MySQL runs a query
```sql
EXPLAIN SELECT * FROM employees WHERE salary > 70000;
```
Important columns:
| Column | Look for |
|---|---|
| `type` | `const` / `eq_ref` / `ref` / `range` = good; `ALL` = full table scan (bad on big tables) |
| `key` | which index was used (NULL = none) |
| `rows` | estimated rows read |
| `Extra` | `Using index` (covering) good; `Using filesort`, `Using temporary` = extra work |

## Quick questions
1. **Clustered vs non-clustered index?** Clustered = rows stored in index order, one per table; non-clustered = separate structure pointing to rows, many allowed.
2. **Why not index every column?** Writes get slower and space increases.
3. **Why B+ tree and not a hash or binary tree?** Balanced, shallow (few disk reads), supports range queries and sorting; hash supports only equality.
4. **Does a view improve performance?** Normally no – it's just a stored query (materialized views can).
5. **Can we create an index on a view?** Not in MySQL (SQL Server has indexed views).
