# 04 – Transactions, ACID, Isolation, MVCC, Logs

(SQL syntax: `../03_sql_basics/16_transactions_dcl_tcl.md`)

## 1. ACID with one example – bank transfer ₹500 A → B

| Property | Question it answers | What goes wrong without it | How the DB guarantees it |
|---|---|---|---|
| **Atomicity** | All or nothing? | A debited, B not credited after crash | **Undo log** – roll back partial work |
| **Consistency** | Rules still true? | Total money changes, balance < 0 | Constraints, triggers, app logic |
| **Isolation** | Do parallel transfers interfere? | Two transfers read the same balance, one is lost | **Locks / MVCC**, isolation levels |
| **Durability** | Survives crash after COMMIT? | "Success" shown, data lost on power cut | **Redo log / WAL** flushed before commit returns |

## 2. Write-Ahead Logging (WAL)
Rule: **write the change to the log (sequential, fast) before writing the data page (random, slow).**

```mermaid
sequenceDiagram
    participant T as Transaction
    participant BP as Buffer pool (RAM)
    participant RL as Redo log (disk)
    participant DF as Data files (disk)
    T->>BP: UPDATE row (page becomes dirty)
    T->>RL: append change record
    T->>RL: COMMIT → fsync log
    RL-->>T: OK (commit is durable now)
    BP-->>DF: later, in background (checkpoint)
```
After a crash: **redo** committed changes from the redo log, **undo** uncommitted ones using the undo log.

| Log | Purpose |
|---|---|
| Redo log (InnoDB) | Durability – replay committed changes |
| Undo log | Atomicity (rollback) + MVCC old versions |
| Binary log (binlog, MySQL server) | Replication + point-in-time recovery |

## 3. Concurrency anomalies

| Anomaly | Timeline |
|---|---|
| **Dirty read** | T2 updates salary to 100 (not committed) → T1 reads 100 → T2 rolls back → T1 used a value that never existed |
| **Non-repeatable read** | T1 reads salary 50 → T2 updates to 60 and commits → T1 reads again: 60 |
| **Phantom read** | T1: `COUNT(*) WHERE dept=1` = 4 → T2 inserts a dept-1 employee, commits → T1 count = 5 |
| **Lost update** | T1 and T2 both read stock=10, both write stock=9 → one sale lost |
| **Write skew** | Two doctors both check "≥2 on call", both go off call → 0 on call |

## 4. Isolation levels

| Level | Dirty | Non-repeatable | Phantom | Typical use |
|---|---|---|---|---|
| READ UNCOMMITTED | ✔ possible | ✔ | ✔ | Almost never |
| READ COMMITTED | ✘ | ✔ | ✔ | PostgreSQL, Oracle, SQL Server default |
| REPEATABLE READ | ✘ | ✘ | ✔ (InnoDB prevents most via gap/next-key locks) | **MySQL default** |
| SERIALIZABLE | ✘ | ✘ | ✘ | Strict correctness, lowest concurrency |

Higher isolation = more correct, less concurrent (more waiting/locking).

## 5. MVCC – Multi-Version Concurrency Control
Instead of making readers wait for writers, the DB keeps **old versions** of rows.
- Each row version has the transaction id that created it; old versions are reached through the **undo log**.
- A reader sees a **snapshot**: only versions committed before its snapshot started.
- **Readers don't block writers, writers don't block readers.** Writers still block writers (row locks).

| | Snapshot taken |
|---|---|
| READ COMMITTED | At **every statement** → sees newly committed data |
| REPEATABLE READ | At the **first read** of the transaction → same data throughout |

## 6. Transaction states
Active → Partially committed → Committed, or Active → Failed → Aborted (rolled back).

## 7. Schedules & serializability (theory)
- **Schedule** = order in which operations of concurrent transactions run.
- **Serial schedule** = one after another (always correct, slow).
- **Serializable schedule** = concurrent, but result equals some serial order.
- **Conflict serializability** – check with a **precedence graph**: no cycle → serializable.
- Conflicting operations: same item, different transactions, at least one is a write (R-W, W-R, W-W).
- **Recoverable schedule**: a transaction commits only after the ones it read from commit. **Cascadeless**: read only committed data (avoids cascading rollbacks).

## Questions
1. **Explain ACID with an example.** Bank transfer table above.
2. **How is durability achieved?** WAL/redo log fsync'd before COMMIT returns; replay after crash.
3. **How is atomicity achieved?** Undo log – roll back partial changes.
4. **What is MVCC?** Multiple row versions so reads see a consistent snapshot without locking.
5. **MySQL default isolation and why?** REPEATABLE READ – consistent snapshot for the whole transaction; also historically needed for statement-based replication.
6. **Fix a lost update?** `SELECT ... FOR UPDATE`, atomic `UPDATE stock = stock - 1 WHERE stock > 0`, or optimistic locking with a version column.
7. **What is a long-running transaction problem?** Holds locks, undo log grows (MVCC history), replication lag – keep transactions short.
