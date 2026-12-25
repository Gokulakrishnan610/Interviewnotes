# 04 – Transactions, ACID, Isolation Levels, SQL Support

(SQL syntax with before and after tables: [Transactions in SQL basics](../03_sql_basics/16_transactions_dcl_tcl.md))

**Reading order for this topic:** this page → [Schedules and serializability](04b_schedules_and_serializability.md) → [Locking and deadlocks](05_concurrency_locking_deadlocks.md) → [Concurrency control protocols](05b_concurrency_control_protocols.md) → [Recovery and ARIES](05c_recovery_and_aries.md).

## 1. What is a transaction?

A **transaction** is a group of operations that must be done **completely or not at all**.

Send ₹500 from Arun to Priya:

```text
1. read(Arun)            1000
2. Arun = Arun - 500
3. write(Arun)            500
        <-- power cut here = ₹500 has disappeared
4. read(Priya)            500
5. Priya = Priya + 500
6. write(Priya)          1000
7. commit
```

`read(X)` brings X from the disk to memory. `write(X)` changes it in memory. The disk is updated later, and that is why recovery is needed.

## 2. Transaction states

```mermaid
stateDiagram-v2
    [*] --> Active
    Active --> PartiallyCommitted: last statement done
    PartiallyCommitted --> Committed: log is safe on disk
    Active --> Failed: error
    PartiallyCommitted --> Failed: crash before the log is saved
    Failed --> Aborted: rollback
    Committed --> [*]
    Aborted --> [*]
```

| State | Meaning |
|---|---|
| **Active** | Running |
| **Partially committed** | The last statement is done, but not yet safe on the disk |
| **Committed** | Permanent. It can't be undone, only corrected with a new transaction |
| **Failed** | It can't continue |
| **Aborted** | Everything is undone. The database can **restart** it (for example after a deadlock) or **kill** it (wrong data) |

## 3. ACID

| Property | Question it answers | What goes wrong without it | How the database does it |
|---|---|---|---|
| **Atomicity** | All or nothing? | Arun loses ₹500, Priya gets nothing | **Undo log**: roll back partial work |
| **Consistency** | Are the rules still true? | The total money changes, or a balance goes below 0 | Constraints, triggers and correct code |
| **Isolation** | Do parallel users disturb each other? | Two withdrawals read the same balance | **Locks and MVCC** |
| **Durability** | Does it survive a crash after COMMIT? | "Success" was shown, but the data is gone | **Redo log** written before COMMIT returns |

**Who is responsible?** Atomicity, isolation and durability are the database's job. Consistency is shared: the database checks the constraints, and your code must do the right steps.

### One scenario for each letter

| Letter | Scenario |
|---|---|
| **A** | You book a train ticket. The payment succeeds, but the seat step fails. The payment must be cancelled |
| **C** | Before the transfer the two accounts have 1500 together. After it, they must still have 1500 |
| **I** | Two people press "book" on seat A1 at the same moment. Only one gets it |
| **D** | The ATM says "transaction successful", and the bank server restarts one second later. The money must still be correct |

## 4. Transaction support in SQL

| Command | Does |
|---|---|
| `START TRANSACTION` / `BEGIN` | Begins one |
| `COMMIT` | Saves everything |
| `ROLLBACK` | Undoes everything |
| `SAVEPOINT s1` / `ROLLBACK TO s1` | Marks a point / goes back to it |
| `SET autocommit = 0` | Stops saving after every statement |
| `SET TRANSACTION ISOLATION LEVEL ...` | Chooses how strict isolation is |

- In MySQL, **autocommit is on**: every single statement is its own transaction until you write `START TRANSACTION`.
- `CREATE`, `ALTER`, `DROP` and `TRUNCATE` **commit automatically** in MySQL. You can't roll them back.

```sql
START TRANSACTION;
UPDATE accounts SET balance = balance - 500 WHERE id = 1 AND balance >= 500;
-- the program checks: was 1 row changed? If not, ROLLBACK
UPDATE accounts SET balance = balance + 500 WHERE id = 2;
COMMIT;
```

## 5. What goes wrong when users work together

The table before every example: Arun 1000, Priya 500. All results below are from a real MySQL server with two sessions.

### Dirty read: reading data that is not committed

| Time | T1 | T2 | T1 sees |
|---|---|---|---|
| 1 | | Sets Arun to 700 (no commit) | |
| 2 | Reads Arun | | **700** |
| 3 | | ROLLBACK | |
| 4 | Reads Arun | | 1000 |

T1 used 700, a value that never really existed. It happens only at READ UNCOMMITTED. At READ COMMITTED, step 2 gives 1000.

### Non-repeatable read: the same row changes

| Time | T1 | T2 | READ COMMITTED | REPEATABLE READ |
|---|---|---|---|---|
| 1 | Reads Arun | | 1000 | 1000 |
| 2 | | Sets 700, commits | | |
| 3 | Reads Arun again | | **700** | 1000 |

### Phantom read: a new row appears

| Time | T1 | T2 | READ COMMITTED | REPEATABLE READ (MySQL) |
|---|---|---|---|---|
| 1 | `COUNT(*)` | | 2 | 2 |
| 2 | | Inserts Ravi, commits | | |
| 3 | `COUNT(*)` again | | **3** | 2 |

### Lost update: one change disappears

Arun withdraws 100 at one ATM and 200 at another. The correct answer is 700.

| Time | T1 | T2 | Balance |
|---|---|---|---|
| 1 | Reads 1000 | | 1000 |
| 2 | | Reads 1000 | 1000 |
| 3 | Writes 900, commits | | 900 |
| 4 | | Writes 800, commits | **800** |

T1's withdrawal is lost. **MySQL's default level does not stop this.** Three fixes:

1. `UPDATE acc SET balance = balance - 200 WHERE id = 1`: no reading first. We tested it and got 700.
2. `SELECT ... FOR UPDATE`: lock the row when you read it.
3. A `version` column ([optimistic locking](05_concurrency_locking_deadlocks.md)).

### Write skew: each one is right, but together they are wrong

Rule: the two accounts **together** must not go below 0. Together they have 1500, so taking out 1000 looks fine to both.

| Time | T1 | T2 |
|---|---|---|
| 1 | Reads the total: 1500 | Reads the total: 1500 |
| 2 | Takes 1000 from Arun | Takes 1000 from Priya |
| 3 | Commits | Commits |

At REPEATABLE READ, the total becomes **−500**. At SERIALIZABLE, MySQL stopped T2 with a deadlock error, and the total stayed at 500.

## 6. Isolation levels

| Level | Dirty read | Non-repeatable read | Phantom | Used by |
|---|---|---|---|---|
| READ UNCOMMITTED | Possible | Possible | Possible | Almost nobody |
| READ COMMITTED | No | Possible | Possible | Default in PostgreSQL, Oracle, SQL Server |
| REPEATABLE READ | No | No | Possible in the standard; MySQL prevents most | **MySQL default** |
| SERIALIZABLE | No | No | No | Strict correctness, slowest |

Higher level = more correct, but more waiting.

**How to choose:** a dashboard → READ COMMITTED. A report that must add up → REPEATABLE READ. Money rules across several rows → SERIALIZABLE or explicit locks.

## 7. MVCC: how reading doesn't block writing

**Multi-Version Concurrency Control** keeps **old versions** of a row.

- Every version has the id of the transaction that made it. Old versions are in the **undo log**.
- A reader sees a **snapshot**: only what was committed before the snapshot.
- **Readers don't block writers, and writers don't block readers.** Two writers on the same row still wait.

| Level | Snapshot is taken |
|---|---|
| READ COMMITTED | At **every statement** |
| REPEATABLE READ | At the **first read** of the transaction |

This explains the tables in section 5.

## 8. Write-Ahead Logging (WAL)

Rule: **write the change to the log before writing the data page.** The log is written in order, which is fast. Data pages are all over the disk, which is slow.

```mermaid
sequenceDiagram
    participant T as Transaction
    participant BP as Buffer pool (RAM)
    participant RL as Redo log (disk)
    participant DF as Data files (disk)
    T->>BP: UPDATE row (page becomes dirty)
    T->>RL: append change record
    T->>RL: COMMIT, force the log to disk
    RL-->>T: OK (commit is durable now)
    BP-->>DF: later, in background (checkpoint)
```

| Log in MySQL | Purpose |
|---|---|
| Redo log | Durability: repeat committed changes |
| Undo log | Atomicity (rollback) and old versions for MVCC |
| Binary log | Replication and point-in-time recovery |

What happens after a crash is on the [recovery page](05c_recovery_and_aries.md).

## Scenario
**"In a shopping app, placing an order means: reduce the stock, create the order, create the payment. Sometimes we find orders without a payment. Why, and what do you do?"**

- **Why:** the three steps are not in one transaction. If the third one fails, the first two stay. That breaks **atomicity**.
- **Fix:** put them between `START TRANSACTION` and `COMMIT`, and `ROLLBACK` on any error.
- **Be careful:** don't call the payment company's website **inside** the transaction. It may take 10 seconds, and the rows stay locked. Save the order as `PENDING`, commit, call the payment, and then update it to `PAID` in a second short transaction.
- **Old data:** find the orders without a payment with a LEFT JOIN, and correct them.

## Say this in the interview
> "A transaction is a unit of work that is all or nothing. ACID means atomicity, consistency, isolation and durability. My example is a bank transfer: the debit and credit must both happen, the total must stay the same, parallel transfers must not disturb each other, and after success the data must survive a crash. The undo log gives atomicity, the redo log gives durability, and locks with MVCC give isolation. MySQL's default level is repeatable read, but it doesn't stop lost updates, so I use an atomic update or SELECT FOR UPDATE."

## Questions
1. **Explain ACID with an example.** The bank transfer above.
2. **How is atomicity done?** With the undo log.
3. **How is durability done?** The redo log is on the disk before COMMIT returns.
4. **Partially committed vs committed?** The last statement is done vs the log is safe on the disk.
5. **What is MVCC?** Several versions of a row, so readers see a snapshot without locks.
6. **What is MySQL's default isolation level?** REPEATABLE READ.
7. **Dirty vs non-repeatable vs phantom read?** Uncommitted data; the same row changed; new rows appeared.
8. **How do you stop a lost update?** Atomic update, `FOR UPDATE`, or a version column.
9. **Can you roll back a DROP TABLE?** Not in MySQL. It commits automatically.
10. **Why are long transactions bad?** They hold locks, the undo log grows, and replicas fall behind.
