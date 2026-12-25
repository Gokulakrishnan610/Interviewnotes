# 05c – Recovery: Logs, Shadow Paging, ARIES

**Recovery** = bringing the database back to a correct state after a failure. It gives the **A** (atomicity) and the **D** (durability) in ACID.

(For backups, see [Backup, recovery and security](12_backup_recovery_security.md).)

## 1. What can fail?

| Failure | Example | How to recover |
|---|---|---|
| **Transaction failure** | Wrong input, deadlock | Undo that one transaction |
| **System crash** | Power cut: memory is lost, the disk is fine | **Use the log** (this page) |
| **Disk failure** | The disk is broken | Restore a backup, then replay the log |

## 2. Why is it a problem?

Changes are made in **memory** (the buffer pool) first and written to the disk later. So at the moment of a crash:

| Situation | Problem | Need |
|---|---|---|
| Committed, but **not yet on the disk** | A promised change is lost | **REDO** |
| Not committed, but **already on the disk** | Half-finished work is there | **UNDO** |

Two choices decide what is needed:

| Choice | Meaning | So we need |
|---|---|---|
| **Steal** | A dirty page may go to the disk **before** commit | UNDO |
| **No-steal** | It may not | No UNDO |
| **Force** | All pages go to the disk **at** commit | No REDO |
| **No-force** | They can go later | REDO |

Most databases use **steal + no-force**. It is the fastest, and it needs both UNDO and REDO.

## 3. The log

The log is a file where every change is written **in order**.

```text
<T1 start>
<T1, A, 1000, 500>        T1 changed A: old value 1000, new value 500
<T1, B, 500, 1000>
<T1 commit>
```

- **Old value** → for UNDO.
- **New value** → for REDO.

**Write-ahead rule:** the log record must reach the disk **before** the changed page does. And a transaction is committed only when its **commit record** is on the disk.

**Checkpoint:** from time to time, the database saves dirty pages and writes a checkpoint in the log. After a crash, it doesn't have to read the log from the very beginning.

## 4. Deferred update (NO-UNDO / REDO)

**Idea:** don't touch the database until commit. Before that, write only to the log.

```text
<T1 start>  <T1, A, 500>  <T1, B, 1000>  <T1 commit>      only new values are needed
<T2 start>  <T2, C, 70>                                    CRASH
```

| Transaction | Commit in the log? | Action |
|---|---|---|
| T1 | Yes | **REDO**: A = 500, B = 1000 |
| T2 | No | **Nothing**. It never touched the database |

- ✅ Simple, no undo.
- ❌ All changes wait in memory until commit, so big transactions are a problem.

## 5. Immediate update (UNDO / REDO)

**Idea:** the database may be changed **before** commit, but the log is always written first.

```text
<T1 start>  <T1, A, 1000, 500>  <T1, B, 500, 1000>  <T1 commit>
<T2 start>  <T2, C, 100, 70>                                       CRASH
```

| Transaction | Commit in the log? | Action |
|---|---|---|
| T2 | No | **UNDO**: C = 100 (old value), working **backwards** |
| T1 | Yes | **REDO**: A = 500, B = 1000 (new values), working **forwards** |

| | Deferred | Immediate |
|---|---|---|
| The database changes | Only after commit | Any time after the log is written |
| Log has | New value | Old and new value |
| After a crash | REDO | UNDO and REDO |
| Steal? | No | Yes |

**Doing it twice is safe.** UNDO and REDO set a fixed value ("C = 100"), not "add 30". This is called **idempotent**. It matters because the computer can crash again **during** recovery.

### With a checkpoint

```text
T1:  ├──────┤ commit
T2:       ├──────────┼─────┤ commit
T3:           ├──────┼───────────────────── not committed
T4:                  │   ├────┤ commit
T5:                  │        ├──────────── not committed
                 checkpoint              CRASH
```

| Transaction | Action |
|---|---|
| T1 | Nothing. It was finished and saved before the checkpoint |
| T2, T4 | REDO |
| T3, T5 | UNDO |

## 6. Shadow paging (NO-UNDO / NO-REDO)

**Idea:** there is no log. Keep the old pages, and write changes to **new** pages.

```text
Before              During the transaction                   Commit

shadow table        shadow table      current table          the current table becomes
 1 → page A          1 → page A        1 → page A             the real one, in ONE disk write
 2 → page B          2 → page B        2 → page B' (new)
```

1. At the start, copy the **page table** (the list of where each page is). One copy is the shadow, and it never changes.
2. Changed pages go to **new** places. Only the current table points to them.
3. **Commit:** change one pointer from the shadow table to the current table.
4. **Crash before commit:** the shadow table still points to the old pages. Throw the new pages away.

| ✅ Good | ❌ Bad |
|---|---|
| No undo, no redo, fast recovery | Pages that belong together get scattered |
| Simple idea | Old pages must be collected (garbage collection) |
| | Copying a big page table is slow |
| | Hard with many transactions at once |

Real life: you edit a **copy** of a document, and rename it over the original at the end. A similar idea, "copy on write", is used in file systems such as ZFS and Btrfs.

## 7. ARIES

**ARIES** (Algorithms for Recovery and Isolation Exploiting Semantics) is the method behind recovery in many real databases, such as IBM Db2 and SQL Server. InnoDB uses similar ideas.

### Three principles

1. **Write-ahead logging.**
2. **Repeat history during redo:** first bring the database back to exactly the moment of the crash, including unfinished work.
3. **Log the undo too:** every undo step writes a **CLR** (compensation log record). If the computer crashes again, finished undo steps are not repeated.

### Words you need

| Word | Meaning |
|---|---|
| **LSN** | Log Sequence Number: the number of a log record, always growing |
| **pageLSN** | On every page: the LSN of the last change to it |
| **Transaction table** | Active transactions and their last LSN |
| **Dirty page table** | Pages changed in memory but maybe not on the disk |
| **recLSN** | In the dirty page table: the **first** LSN that made the page dirty |
| **CLR** | A log record that says "I undid this" |

### Three phases

```mermaid
flowchart LR
    A[1. ANALYSIS<br/>from the last checkpoint forward<br/>who was active? which pages were dirty?] --> B[2. REDO<br/>from the smallest recLSN forward<br/>repeat everything]
    B --> C[3. UNDO<br/>from the end backward<br/>remove the losers]
```

### Worked example

Before the crash: A = 100, B = 50, C = 10, D = 5. Items A and D are on page P1, B on P2, C on P3.

| LSN | Log record |
|---|---|
| 10 | T1 changes A on P1: 100 → 80 |
| 20 | T2 changes B on P2: 50 → 70 |
| 30 | T1 commit |
| 40 | **Checkpoint**: active = {T2, last LSN 20}; dirty = {P1: 10, P2: 20} |
| 50 | T3 changes C on P3: 10 → 15 |
| 60 | T2 changes D on P1: 5 → 9 |
| 70 | T3 commit |
| | **CRASH** |

On the disk at that moment: P1 was saved after LSN 10 (A = 80, D = 5, pageLSN 10). P2 and P3 still have the old values (pageLSN 0).

**Phase 1, Analysis** (from LSN 40 forward):

| Read | Transaction table | Dirty page table |
|---|---|---|
| Checkpoint | T2: 20 | P1: 10, P2: 20 |
| LSN 50 | T2: 20, T3: 50 | + P3: 50 |
| LSN 60 | **T2: 60**, T3: 50 | P1 stays 10 (the first LSN) |
| LSN 70 | T2: 60 | Same |

Result: **T2 is the loser** (no commit). T1 and T3 are winners. Redo starts at the smallest recLSN: **10**.

**Phase 2, Redo** (from LSN 10 forward). Repeat a change only if the page doesn't have it yet:

| LSN | Page | pageLSN on the page | Action |
|---|---|---|---|
| 10 | P1 | 10 | Skip, it is already there |
| 20 | P2 | 0 | **Redo** B = 70 (even though T2 is a loser!) |
| 50 | P3 | 0 | **Redo** C = 15 |
| 60 | P1 | 10 | **Redo** D = 9 |

Now: A = 80, B = 70, C = 15, D = 9. This is exactly the state at the crash.

**Phase 3, Undo** (T2 only, backwards):

| Undo LSN | Action | New log record |
|---|---|---|
| 60 | D = 5 | LSN 80: CLR for 60, next to undo is 20 |
| 20 | B = 50 | LSN 90: CLR for 20, nothing left |
| | | LSN 100: T2 end |

**Final: A = 80, B = 50, C = 15, D = 5.** T1 and T3 are saved, and T2 is gone. ✅

**If it crashes again after LSN 80:** the CLR says "next to undo is 20", so LSN 60 is not undone twice.

## 8. All methods compared

| Method | UNDO? | REDO? | Log? |
|---|---|---|---|
| Deferred update | No | Yes | Yes |
| Immediate update | Yes | Yes | Yes |
| Shadow paging | No | No | No |
| **ARIES** | Yes | Yes | Yes, with LSNs and CLRs |

## Scenario
**"The power went off in the data centre at 3:00 PM. At 2:59:59 a customer saw 'Payment successful'. Another customer's payment was still running. What does the database do when it starts?"**

1. **Successful payment:** the commit record was forced to the log before "successful" was shown. The data page may not be on the disk, so the database **redoes** it. The customer is safe.
2. **Running payment:** there is no commit record, so the database **undoes** it. No half payment stays.
3. **Time taken:** it depends on how much log there is since the last **checkpoint**. More checkpoints mean a faster start, but more disk work every day.
4. **What if the disk itself died?** The log on that disk is gone too. You need a **replica** or a **backup plus binary log**.

## Say this in the interview
> "Changes are made in memory first, so after a crash some committed data may be missing on the disk and some uncommitted data may be there. The database writes every change to a log before the data page. This is write-ahead logging. In ARIES, recovery has three phases. Analysis reads the log from the last checkpoint and finds the unfinished transactions and dirty pages. Redo repeats all changes to reach the exact state of the crash. Undo then removes the unfinished transactions and writes compensation records, so it is safe even if there is another crash."

## Questions
1. **Deferred vs immediate update?** Write to the database only after commit (REDO only) vs any time after logging (UNDO and REDO).
2. **What is write-ahead logging?** The log goes to the disk before the data.
3. **What is a checkpoint?** A saved point in the log, so recovery doesn't start from the beginning.
4. **What is shadow paging?** Changes go to new pages, and commit switches one pointer. No undo or redo.
5. **The three phases of ARIES?** Analysis, redo, undo.
6. **Why does ARIES redo the losers too?** To reach the exact state of the crash first. Then undo is simple and correct.
7. **What is an LSN?** The number of a log record. Comparing it with the pageLSN tells whether a change is already on the page.
8. **What is a CLR?** A log record for an undo step, so that it is never undone twice.
9. **Steal and no-force?** Dirty pages may go to disk before commit, and need not go at commit. It is fast and needs undo and redo.
10. **Why must undo and redo be idempotent?** Recovery itself can crash and start again.
