# 05 – Concurrency Control, Locking, Deadlocks

## 1. Lock types

| Lock | Others can read? | Others can write? | SQL |
|---|---|---|---|
| **Shared (S)** / read lock | ✅ | ❌ | `SELECT ... FOR SHARE` |
| **Exclusive (X)** / write lock | ❌ (locking reads) – MVCC plain reads still work | ❌ | `SELECT ... FOR UPDATE`, UPDATE, DELETE |

Compatibility: S+S ✅, S+X ❌, X+X ❌.

### Granularity
| Level | Concurrency | Overhead |
|---|---|---|
| Database | lowest | lowest |
| Table (MyISAM, `LOCK TABLES`) | low | low |
| Page | medium | medium |
| **Row** (InnoDB) | high | higher |

InnoDB extras: **intention locks** (IS/IX at table level to say "I'll lock rows"), **gap locks** (lock the gap between index records to stop phantom inserts), **next-key lock** (row + gap before it), **auto-inc lock**.

⚠️ InnoDB locks **index records**. `UPDATE ... WHERE non_indexed_col = x` scans and locks many rows → index columns used in UPDATE/DELETE WHERE.

## 2. Two-Phase Locking (2PL)
1. **Growing phase** – only acquire locks.
2. **Shrinking phase** – only release locks.
Guarantees conflict-serializability. **Strict 2PL** holds X locks until commit (what real DBs do) → no cascading rollbacks. 2PL can still deadlock.

## 3. Pessimistic vs Optimistic locking

| | Pessimistic | Optimistic |
|---|---|---|
| Idea | "Conflicts are likely – lock first" | "Conflicts are rare – check at the end" |
| How | `SELECT ... FOR UPDATE` | `version` column; update only if version unchanged |
| Good for | High contention (seat booking, inventory of a hot item) | Low contention, web forms, long user think-time |
| Cost | Waiting, deadlocks | Retries when conflict happens |

Optimistic locking:
```sql
SELECT id, stock, version FROM products WHERE id = 7;          -- stock 10, version 3

UPDATE products
SET stock = 9, version = version + 1
WHERE id = 7 AND version = 3;                                 -- 0 rows updated → someone else changed it → retry
```
(JPA/Hibernate does this with `@Version`.)

Simplest fix for counters – **atomic update**, no read first:
```sql
UPDATE products SET stock = stock - 1 WHERE id = 7 AND stock > 0;   -- rows affected = 0 → out of stock
```

## 4. Deadlock
Two (or more) transactions each wait for a lock the other holds → nobody can proceed.

```mermaid
flowchart LR
    T1[T1 holds row A<br/>wants row B] -->|waits for| T2[T2 holds row B<br/>wants row A]
    T2 -->|waits for| T1
```
```sql
-- T1                                   -- T2
UPDATE acc SET b=b-1 WHERE id=1;        UPDATE acc SET b=b-1 WHERE id=2;
UPDATE acc SET b=b+1 WHERE id=2; -- waits   UPDATE acc SET b=b+1 WHERE id=1; -- waits → DEADLOCK
```

### Four necessary conditions (Coffman)
1. Mutual exclusion 2. Hold and wait 3. No preemption 4. Circular wait – break any one to prevent deadlock.

### How databases handle it
- **Detection**: InnoDB builds a **wait-for graph**; on a cycle it rolls back the cheaper transaction (`ERROR 1213: Deadlock found`). `SHOW ENGINE INNODB STATUS` shows the latest deadlock.
- **Timeout**: `innodb_lock_wait_timeout` (default 50 s).
- Theory schemes: **wait-die** and **wound-wait** (timestamp-based prevention).

### How YOU avoid deadlocks
1. Access rows/tables in the **same order** everywhere (e.g. always lock the lower account id first).
2. Keep transactions **short**; no user input inside a transaction.
3. Use proper **indexes** so fewer rows get locked.
4. Use lower isolation (READ COMMITTED reduces gap locks) where safe.
5. **Retry** the transaction on deadlock error in application code.

## 5. Starvation & livelock
- **Starvation**: one transaction keeps getting rolled back / never gets the lock. Fix: priority by age (wait-die/wound-wait).
- **Livelock**: transactions keep reacting to each other and retrying without progress. Fix: random back-off.

## Scenario questions
1. **Two users book the last movie seat at the same time. How do you prevent double booking?**
   `UNIQUE(show_id, seat_no)` on bookings (DB rejects the second insert), or `SELECT ... FOR UPDATE` on the seat row, or optimistic version check. Mention the unique constraint – it's the simplest and safest.
2. **Flash sale: 1000 users buy 10 items.** Atomic `UPDATE stock = stock - 1 WHERE stock > 0` + check affected rows; for huge load, decrement in Redis first, queue orders.
3. **Deadlocks appear in production logs – what do you do?** Read `SHOW ENGINE INNODB STATUS`, find the two statements, make lock order consistent, add missing indexes, shorten transactions, add retry.
