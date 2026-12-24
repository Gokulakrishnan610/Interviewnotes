# SQL A to Z – Study Guide (MySQL)

Read the files **in order**. Every example uses the same small database in
[`sample_db.sql`](sample_db.sql), so you can run every query yourself and check the answer.

```bash
mysql -u root -p < sample_db.sql      # creates database "company" with 4 tables
mysql -u root -p company              # open it and start typing queries
```

> **How to read the examples:** each section shows the **input** tables first (only the columns that matter), then the query,
> then the **output**. INSERT, UPDATE and DELETE show the table **before** and **after**. All outputs come from a real MySQL 26.10 server.
> MySQL prints salaries as `90000.00`; the notes drop the extra zeros.

## Roadmap

| # | File | What you learn |
|---|------|----------------|
| 01 | [01_introduction.md](01_introduction.md) | Database, RDBMS, table/row/column, SQL command categories (DDL/DML/DQL/DCL/TCL) |
| 02 | [02_data_types.md](02_data_types.md) | Numbers, strings, dates, boolean, JSON, CHAR vs VARCHAR, DECIMAL vs FLOAT |
| 03 | [03_ddl_create_alter_drop.md](03_ddl_create_alter_drop.md) | CREATE, ALTER, DROP, TRUNCATE, RENAME |
| 04 | [04_constraints_and_keys.md](04_constraints_and_keys.md) | PRIMARY / FOREIGN / UNIQUE / NOT NULL / CHECK / DEFAULT, all kinds of keys |
| 05 | [05_dml_insert_update_delete.md](05_dml_insert_update_delete.md) | INSERT, UPDATE, DELETE, DELETE vs TRUNCATE vs DROP |
| 06 | [06_select_and_where.md](06_select_and_where.md) | SELECT, WHERE, operators, LIKE, IN, BETWEEN, IS NULL, aliases |
| 07 | [07_order_limit_distinct.md](07_order_limit_distinct.md) | ORDER BY, LIMIT/OFFSET, DISTINCT, pagination |
| 08 | [08_functions.md](08_functions.md) | String, number, date, NULL and conversion functions |
| 09 | [09_aggregate_group_by_having.md](09_aggregate_group_by_having.md) | COUNT/SUM/AVG/MIN/MAX, GROUP BY, HAVING, WHERE vs HAVING |
| 10 | [10_joins.md](10_joins.md) | INNER, LEFT, RIGHT, FULL, CROSS, SELF joins with diagrams |
| 11 | [11_subqueries_and_cte.md](11_subqueries_and_cte.md) | Subqueries (single/multi row, correlated), EXISTS, CTE (`WITH`), recursive CTE |
| 12 | [12_set_operations.md](12_set_operations.md) | UNION, UNION ALL, INTERSECT, EXCEPT |
| 13 | [13_case_and_null.md](13_case_and_null.md) | CASE WHEN, IF, COALESCE, NULL rules |
| 14 | [14_views_and_indexes.md](14_views_and_indexes.md) | Views, indexes, EXPLAIN |
| 15 | [15_window_functions.md](15_window_functions.md) | ROW_NUMBER, RANK, DENSE_RANK, LAG/LEAD, running totals |
| 16 | [16_transactions_dcl_tcl.md](16_transactions_dcl_tcl.md) | COMMIT, ROLLBACK, SAVEPOINT, GRANT, REVOKE |
| 17 | [17_procedures_functions_triggers.md](17_procedures_functions_triggers.md) | Stored procedures, user functions, triggers |
| 18 | [18_query_execution_order.md](18_query_execution_order.md) | The order SQL actually runs a query (very common question) |
| 19 | [19_practice_problems.md](19_practice_problems.md) | 50 problems on the sample DB, easy → hard, with answers |
| 20 | [20_classic_interview_queries.md](20_classic_interview_queries.md) | Nth highest salary, duplicates, top-N per group, etc. |
| 21 | [21_sql_cheatsheet.md](21_sql_cheatsheet.md) | Everything on one page for last-minute revision |

## The sample database (used everywhere)

```mermaid
erDiagram
    DEPARTMENTS ||--o{ EMPLOYEES : "has"
    DEPARTMENTS ||--o{ PROJECTS : "owns"
    EMPLOYEES ||--o{ EMPLOYEES : "manages"
    EMPLOYEES ||--o{ EMP_PROJECTS : "works on"
    PROJECTS ||--o{ EMP_PROJECTS : "has"

    DEPARTMENTS {
        INT dept_id PK
        VARCHAR dept_name
        VARCHAR location
    }
    EMPLOYEES {
        INT emp_id PK
        VARCHAR name
        VARCHAR email
        CHAR gender
        DECIMAL salary
        DATE hire_date
        INT dept_id FK
        INT manager_id FK
    }
    PROJECTS {
        INT project_id PK
        VARCHAR project_name
        DECIMAL budget
        INT dept_id FK
    }
    EMP_PROJECTS {
        INT emp_id PK,FK
        INT project_id PK,FK
        VARCHAR role
    }
```

### departments
| dept_id | dept_name | location |
|---|---|---|
| 1 | Engineering | Chennai |
| 2 | Sales | Mumbai |
| 3 | HR | Chennai |
| 4 | Support | Bangalore |

### employees
| emp_id | name | gender | salary | hire_date | dept_id | manager_id |
|---|---|---|---|---|---|---|
| 1 | Arun | M | 90000 | 2019-03-10 | 1 | NULL |
| 2 | Priya | F | 75000 | 2020-07-01 | 1 | 1 |
| 3 | Karthik | M | 60000 | 2021-01-15 | 1 | 1 |
| 4 | Divya | F | 60000 | 2022-05-20 | 1 | 2 |
| 5 | Rahul | M | 80000 | 2018-11-05 | 2 | NULL |
| 6 | Sneha | F | 55000 | 2021-09-12 | 2 | 5 |
| 7 | Vijay | M | 45000 | 2023-02-01 | 2 | 5 |
| 8 | Meena | F | 70000 | 2017-06-18 | 3 | NULL |
| 9 | Suresh | M | 40000 | 2023-08-08 | 3 | 8 |
| 10 | Anitha | F | 50000 | 2024-01-10 | NULL | NULL |

(email = `<lowercase name>@company.com`)

### projects
| project_id | project_name | budget | dept_id |
|---|---|---|---|
| 101 | CRM Revamp | 500000 | 1 |
| 102 | Mobile App | 300000 | 1 |
| 103 | Sales Portal | 200000 | 2 |
| 104 | Hiring Tool | 100000 | 3 |
| 105 | Chatbot | 150000 | 4 |

### emp_projects
| emp_id | project_id | role |
|---|---|---|
| 1 | 101 | Lead |
| 2 | 101 | Developer |
| 2 | 102 | Developer |
| 3 | 102 | Developer |
| 4 | 102 | Tester |
| 5 | 103 | Lead |
| 6 | 103 | Analyst |
| 8 | 104 | Lead |

**Traps built into the data (on purpose):**
- `Support` department has **no employees** → shows up only in LEFT/RIGHT joins.
- `Anitha` has **no department** (NULL) → disappears in INNER joins.
- `Karthik` and `Divya` have the **same salary** (60000) → RANK vs DENSE_RANK, duplicates.
- `Chatbot` project has **nobody** assigned.
- `manager_id` points to the same table → SELF join.
