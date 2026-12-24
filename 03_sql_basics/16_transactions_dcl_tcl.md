# 16 – Transactions (TCL) and Permissions (DCL)

## Part A: Transactions

A **transaction** is a group of SQL statements that must succeed **all together or not at all**.

Classic example – transfer ₹500 from A to B:
```sql
START TRANSACTION;                                     -- or BEGIN
UPDATE accounts SET balance = balance - 500 WHERE id = 'A';
UPDATE accounts SET balance = balance + 500 WHERE id = 'B';
COMMIT;                                                -- save both
```
The `accounts` table after each step:

<div class="io">
<div>

**Before**

| id | balance |
|---|---|
| A | 2000 |
| B | 1000 |

</div>
<div>

**After the first UPDATE**

| id | balance |
|---|---|
| A | 1500 |
| B | 1000 |

</div>
<div>

**After the second UPDATE + COMMIT**

| id | balance |
|---|---|
| A | 1500 |
| B | 1500 |

</div>
<div>

**If it fails after the first UPDATE: ROLLBACK**

| id | balance |
|---|---|
| A | 2000 |
| B | 1000 |

</div>
</div>

The total stays 3000 before and after. Only the half-done step in the middle shows 2500.

If the server crashes after the first UPDATE, without a transaction A loses money and B gets nothing.
With a transaction, the half-done work is **rolled back** automatically.

```mermaid
stateDiagram-v2
    [*] --> Active: START TRANSACTION
    Active --> PartiallyCommitted: last statement done
    PartiallyCommitted --> Committed: COMMIT
    Active --> Failed: error
    PartiallyCommitted --> Failed: error while saving
    Failed --> Aborted: ROLLBACK
    Committed --> [*]
    Aborted --> [*]
```

### TCL commands
| Command | Meaning |
|---|---|
| `START TRANSACTION` / `BEGIN` | start |
| `COMMIT` | save permanently |
| `ROLLBACK` | undo everything since start |
| `SAVEPOINT name` | a checkpoint inside the transaction |
| `ROLLBACK TO name` | undo only up to the savepoint |
| `RELEASE SAVEPOINT name` | remove a savepoint |
| `SET autocommit = 0/1` | MySQL commits each statement automatically by default (1) |

```sql
START TRANSACTION;
UPDATE employees SET salary = salary + 1000 WHERE dept_id = 1;
SAVEPOINT after_eng;
UPDATE employees SET salary = salary + 1000 WHERE dept_id = 2;
ROLLBACK TO after_eng;     -- undo only the Sales raise
COMMIT;                    -- Engineering raise is saved
```

<div class="io">
<div>

**1. Start**

| name | dept_id | salary |
|---|---|---|
| Arun | 1 | 90000 |
| Priya | 1 | 75000 |
| Karthik | 1 | 60000 |
| Divya | 1 | 60000 |
| Rahul | 2 | 80000 |
| Sneha | 2 | 55000 |
| Vijay | 2 | 45000 |

</div>
<div>

**2. At the savepoint** (dept 1 raised)

| name | dept_id | salary |
|---|---|---|
| Arun | 1 | 91000 |
| Priya | 1 | 76000 |
| Karthik | 1 | 61000 |
| Divya | 1 | 61000 |
| Rahul | 2 | 80000 |
| Sneha | 2 | 55000 |
| Vijay | 2 | 45000 |

</div>
<div>

**3. After the Sales raise**

| name | dept_id | salary |
|---|---|---|
| Arun | 1 | 91000 |
| Priya | 1 | 76000 |
| Karthik | 1 | 61000 |
| Divya | 1 | 61000 |
| Rahul | 2 | 81000 |
| Sneha | 2 | 56000 |
| Vijay | 2 | 46000 |

</div>
<div>

**4. After ROLLBACK TO + COMMIT**

| name | dept_id | salary |
|---|---|---|
| Arun | 1 | 91000 |
| Priya | 1 | 76000 |
| Karthik | 1 | 61000 |
| Divya | 1 | 61000 |
| Rahul | 2 | 80000 |
| Sneha | 2 | 55000 |
| Vijay | 2 | 45000 |

</div>
</div>

**Notes**
- DDL (`CREATE`, `ALTER`, `DROP`, `TRUNCATE`) causes an **implicit COMMIT** in MySQL.
- Only transactional engines (InnoDB) support this; MyISAM does not.

### ACID properties (must know)
| Letter | Property | Meaning | How DB ensures it |
|---|---|---|---|
| **A** | Atomicity | All or nothing | Undo log / rollback |
| **C** | Consistency | DB moves from one valid state to another (constraints hold) | Constraints, triggers, app logic |
| **I** | Isolation | Concurrent transactions don't disturb each other | Locks, MVCC, isolation levels |
| **D** | Durability | Once committed, survives crashes | Redo log (write-ahead log), flush to disk |

### Isolation problems and levels
| Problem | What happens |
|---|---|
| **Dirty read** | T1 reads data T2 changed but hasn't committed (T2 may roll back) |
| **Non-repeatable read** | T1 reads a row twice and gets different values (T2 updated + committed in between) |
| **Phantom read** | T1 runs the same query twice and gets **new rows** (T2 inserted) |
| **Lost update** | Two transactions read-then-write the same row; one write is overwritten |

| Isolation level | Dirty read | Non-repeatable | Phantom |
|---|---|---|---|
| READ UNCOMMITTED | possible | possible | possible |
| READ COMMITTED | ❌ | possible | possible |
| **REPEATABLE READ** (MySQL default) | ❌ | ❌ | mostly prevented in InnoDB (gap locks) |
| SERIALIZABLE | ❌ | ❌ | ❌ (slowest) |

```sql
SELECT @@transaction_isolation;
SET SESSION TRANSACTION ISOLATION LEVEL READ COMMITTED;
```

### Locking in SQL
```sql
START TRANSACTION;
SELECT balance FROM accounts WHERE id = 'A' FOR UPDATE;   -- exclusive row lock, others wait
UPDATE accounts SET balance = balance - 500 WHERE id = 'A';
COMMIT;                                                   -- lock released

SELECT ... FOR SHARE;     -- shared lock (others can read, not write)
```
More on locks/deadlocks in `../04_database_questions/05_concurrency_locking_deadlocks.md`.

---

## Part B: DCL – users and permissions

```sql
CREATE USER 'intern'@'localhost' IDENTIFIED BY 'StrongPass#1';

GRANT SELECT ON company.* TO 'intern'@'localhost';                       -- read whole DB
GRANT SELECT, INSERT, UPDATE ON company.employees TO 'intern'@'localhost';
GRANT ALL PRIVILEGES ON company.* TO 'admin'@'%';                         -- % = any host
GRANT SELECT (name, email) ON company.employees TO 'intern'@'localhost';  -- column level

SHOW GRANTS FOR 'intern'@'localhost';
REVOKE INSERT, UPDATE ON company.employees FROM 'intern'@'localhost';
DROP USER 'intern'@'localhost';

-- roles (MySQL 8)
CREATE ROLE 'readonly';
GRANT SELECT ON company.* TO 'readonly';
GRANT 'readonly' TO 'intern'@'localhost';
```
Principle of **least privilege**: give only what is needed.

## Quick questions
1. **COMMIT vs ROLLBACK?** Save vs undo the current transaction.
2. **Can you rollback a TRUNCATE in MySQL?** No – DDL auto-commits.
3. **Default isolation level?** MySQL InnoDB: REPEATABLE READ. PostgreSQL/Oracle/SQL Server: READ COMMITTED.
4. **What is autocommit?** Each statement is its own transaction and is committed immediately.
5. **What is a savepoint?** A marker to partially roll back a transaction.
