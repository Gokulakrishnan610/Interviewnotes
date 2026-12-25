# 05b – Concurrency Control Protocols

A **protocol** is a set of rules every transaction follows, so that the result is always [serializable](04b_schedules_and_serializability.md).

| Protocol | Idea in one line | Real life |
|---|---|---|
| **Two-phase locking** | Lock before you use | Take the key of the room first |
| **Timestamp ordering** | Older transactions go first | Token numbers at a bank |
| **Validation (optimistic)** | Work freely, check at the end | Fill the form, checked when you submit |
| **Multiversion (MVCC)** | Keep old copies for readers | Old editions of a book stay in the library |
| **Snapshot isolation** | Everybody works on a photo of the data | Working on your own copy of a file |

## 1. Two-Phase Locking (2PL)

**Rule:** once you release **any** lock, you can't take a new one.

```text
locks held
  4 |            ● lock point
  3 |         ●     ●
  2 |      ●           ●
  1 |   ●                 ●
    └──────────────────────────► time
       growing  |  shrinking
```

- **Growing phase:** only take locks.
- **Shrinking phase:** only release locks.
- **Lock point:** the moment it has all its locks. The serial order is the order of the lock points.

### Why is a simple "lock, use, unlock" not enough?

T1 moves 100 from A to B. T2 prints A + B. Start: A = 1000, B = 500.

| T1 | T2 | Problem |
|---|---|---|
| lock A, A = 900, **unlock A** | | Unlocked too early |
| | lock A, read 900, unlock | |
| | lock B, read 500, unlock | Prints **1400** ❌ |
| lock B, B = 600, unlock B | | |

With 2PL, T1 must lock B **before** it unlocks A. Then T2 can't see the half-finished state, and it prints 1500.

### The four kinds of 2PL

| Kind | Rule | Deadlock possible? | Cascading rollback? |
|---|---|---|---|
| **Basic** | Grow, then shrink | Yes | Yes |
| **Conservative (static)** | Take **all** locks before starting | **No** | Yes |
| **Strict** | Keep **write** locks until commit | Yes | **No** |
| **Rigorous** | Keep **all** locks until commit | Yes | **No** |

Conservative is hard to use, because you must know every row in advance. Databases that use locking follow **strict or rigorous** 2PL.

**Lock conversion:** a shared lock can be **upgraded** to exclusive in the growing phase, and **downgraded** in the shrinking phase.

## 2. Multiple granularity locking

You can lock different sizes: **database → table → page → row**.

| Lock a | Good | Bad |
|---|---|---|
| Row | Many users at once | Many locks to manage |
| Table | One lock is enough | Everyone else waits |

**Problem:** T1 locked row 5. T2 wants to lock the whole table. Must T2 check a million rows? **No. Intention locks** solve it: before locking a row, T1 puts a small sign on the table saying "I have locked something inside".

| Lock | Meaning |
|---|---|
| **S** | I read all of this |
| **X** | I write all of this |
| **IS** | I will read some rows inside |
| **IX** | I will write some rows inside |
| **SIX** | I read all of it and will write some rows |

**Can two transactions hold these on the same table?**

| | IS | IX | S | SIX | X |
|---|---|---|---|---|---|
| **IS** | ✅ | ✅ | ✅ | ✅ | ❌ |
| **IX** | ✅ | ✅ | ❌ | ❌ | ❌ |
| **S** | ✅ | ❌ | ✅ | ❌ | ❌ |
| **SIX** | ✅ | ❌ | ❌ | ❌ | ❌ |
| **X** | ❌ | ❌ | ❌ | ❌ | ❌ |

**Rules:** take locks from the **top down** (table, then row). Release them from the **bottom up**.

**Example:** T1 updates row 5: IX on the table, X on row 5. T2 updates row 9: IX on the table (IX and IX are fine), X on row 9. Both work. T3 wants to read the whole table with S: S and IX don't fit, so T3 waits.

## 3. Timestamp ordering

There are **no locks**, so there is **no deadlock**. Every transaction gets a number when it starts: TS(T). Smaller = older.

Every item remembers two numbers:

- **RTS(A):** the largest timestamp that **read** A.
- **WTS(A):** the largest timestamp that **wrote** A.

| T wants to | Refused if | Why | Otherwise |
|---|---|---|---|
| **Read A** | TS(T) < WTS(A) | Somebody younger already changed it | RTS(A) = max(RTS(A), TS(T)) |
| **Write A** | TS(T) < RTS(A) or TS(T) < WTS(A) | Somebody younger already read or wrote it | WTS(A) = TS(T) |

"Refused" means T is **rolled back and started again with a new, larger timestamp**.

### Example: T1 has timestamp 5, T2 has 10

| Step | Check | Result | RTS(A) | WTS(A) |
|---|---|---|---|---|
| T1 reads A | 5 ≥ 0 | OK | 5 | 0 |
| T2 reads A | 10 ≥ 0 | OK | 10 | 0 |
| T1 writes A | 5 < RTS 10 | **Rolled back** | 10 | 0 |
| T2 writes A | 10 ≥ 10 and 10 ≥ 0 | OK | 10 | 10 |

T1 starts again with timestamp 15. The lost update can't happen.

**Thomas' write rule:** if TS(T) < WTS(A) (but nobody younger has **read** A), just **skip** the old write. A younger transaction has already replaced it, so nobody needs it. This allows some view-serializable schedules.

**Weak point:** a long transaction can be rolled back again and again (**starvation**).

## 4. Validation (optimistic) protocol

Hope that nobody conflicts, and check only at the end. Three phases:

```mermaid
flowchart LR
    R[1. Read phase<br/>work on private copies] --> V{2. Validation<br/>did anyone disturb me?}
    V -- No --> W[3. Write phase<br/>save to the database]
    V -- Yes --> X[Roll back and retry]
```

When Tj is checked against an **older** Ti, one of these must be true:

1. Ti finished before Tj started.
2. Ti finished writing before Tj's validation, **and** nothing that Ti wrote was read by Tj.

**Example:** Ti wrote {A}. Tj read {B, C} → passes. Tj read {A, B} → fails, because its A is old.

| Good for | Bad for |
|---|---|
| Mostly reading, few conflicts | Many conflicts: the work is thrown away and repeated |

The **version column** in your application is the same idea ([example](05_concurrency_locking_deadlocks.md)).

## 5. Multiversion protocols

A write doesn't replace the old value. It makes a **new version**. So a **read never waits and is never refused**. It just gets the right old version.

| Version of A | Value | Written by (WTS) |
|---|---|---|
| A0 | 1000 | 0 |
| A1 | 900 | 5 |
| A2 | 700 | 12 |

A transaction with timestamp **10** reads A: the newest version with WTS ≤ 10 is **A1 = 900**. With locks it would wait for the writer. With simple timestamps it would be rolled back.

| Kind | How |
|---|---|
| **Multiversion timestamp ordering** | As above. A write is refused if a younger transaction already read the version before it |
| **Multiversion 2PL** | Read-only transactions read versions. Writers use strict 2PL |

**Cost:** old versions take space and must be cleaned up (purge in MySQL, VACUUM in PostgreSQL).

## 6. Snapshot isolation

Every transaction works on a **snapshot**: the committed data at the moment it started.

- Reads never wait.
- Two transactions that change the **same row**: the **first committer wins**, and the other is rolled back.

| Stops | Doesn't stop |
|---|---|
| Dirty read, non-repeatable read, phantom, lost update | **Write skew** |

**Write skew example:** at least one doctor must be on call. Dr. Ravi and Dr. Priya both see "2 on call" in their snapshots, and both leave. They changed **different rows**, so there is no conflict. Now nobody is on call. [Tested with bank accounts](04_transactions_acid_isolation.md).

**Fix:** use SERIALIZABLE, or lock the rows you read with `FOR UPDATE`.

**Real databases:** PostgreSQL's REPEATABLE READ is snapshot isolation. MySQL's REPEATABLE READ also uses a snapshot, but it does **not** have "first committer wins", so a lost update is possible.

## 7. Deadlock handling

| Method | How |
|---|---|
| **Prevention** | Make a cycle impossible: lock in a fixed order, take all locks first, or use timestamps |
| **Detection** | Draw the **wait-for graph**. A cycle = deadlock. Roll back one victim |
| **Timeout** | Waited too long? Roll back |

### Wait-die and wound-wait

T1 is **older** (timestamp 5). T2 is **younger** (timestamp 10).

| | **Wait-die** | **Wound-wait** |
|---|---|---|
| Older wants a lock held by younger | Older **waits** | Older **wounds**: the younger is rolled back |
| Younger wants a lock held by older | Younger **dies** (rolled back) | Younger **waits** |
| Remember | "Old people wait, young ones die" | "Old people push young ones out" |
| Rollbacks | More | Fewer |

In both, the **younger** one is rolled back and restarts with its **old timestamp**. So it becomes the oldest one day, and there is no starvation.

**How is the victim chosen in detection?** The one that has done the least work, holds the fewest locks, or was not chosen many times before.

## 8. All protocols compared

| | 2PL | Timestamp | Validation | MVCC / snapshot |
|---|---|---|---|---|
| Uses locks | Yes | No | No | Only between writers |
| Deadlock | Possible | No | No | Possible between writers |
| On conflict | Wait | Roll back | Roll back at the end | Readers: nothing. Writers: wait or roll back |
| Best for | Many writes | Short transactions | Mostly reads | Mixed work, most real systems |
| Used in | SQL Server, MySQL writes | Some distributed systems | Optimistic locking in apps | PostgreSQL, Oracle, MySQL reads |

## Scenario
**"You build IRCTC Tatkal booking. At 10 AM, one lakh people want 100 seats. Which concurrency control?"**

- **Optimistic:** a bad choice. Almost everyone conflicts, so nearly all the work is thrown away.
- **Pessimistic (2PL):** correct. Lock one seat row with `SELECT ... FOR UPDATE`. In MySQL, add `SKIP LOCKED` so that a user gets the next free seat and doesn't wait for a locked one.
- **Keep it short:** hold the seat with a status `HELD` and an end time, commit, and take the payment **outside** the transaction.
- **Safety net:** `UNIQUE(train_id, date, seat_no)`, so the database refuses a double booking even if the code has a bug.
- **Too many users:** put them in a queue first.

**"And for editing a wiki page?"** Two people rarely edit the same page at the same time, so use **optimistic** locking with a version number.

## Say this in the interview
> "Concurrency control makes parallel transactions behave as if they ran one by one. The main method is two-phase locking: a growing phase where we take locks and a shrinking phase where we release them. Real databases use the strict form and keep write locks until commit. Timestamp ordering uses start times instead of locks, so there is no deadlock, but more rollbacks. Validation works on private copies and checks at the end, which is good when conflicts are rare. MVCC keeps old versions, so readers and writers don't block each other. Most databases today combine MVCC for reads with locks for writes."

## Questions
1. **What is 2PL?** After releasing one lock, you can't take another. It guarantees conflict serializability.
2. **Does 2PL prevent deadlock?** No, only the conservative kind does.
3. **Strict vs rigorous 2PL?** Write locks until commit vs all locks until commit.
4. **Why intention locks?** To know quickly that something inside a table is locked, without checking every row.
5. **What is a SIX lock?** Shared on the whole table plus the intention to write some rows.
6. **Does timestamp ordering have deadlocks?** No, because nobody waits. But starvation is possible.
7. **What is Thomas' write rule?** Ignore an old write that a younger transaction has already replaced.
8. **The three phases of validation?** Read, validate, write.
9. **What can snapshot isolation not stop?** Write skew.
10. **Wait-die vs wound-wait?** The older waits or the younger dies; the older pushes out the younger, or the younger waits.
