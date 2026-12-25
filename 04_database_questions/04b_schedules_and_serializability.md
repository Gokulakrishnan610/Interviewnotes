# 04b – Schedules and Serializability

## 1. Why run transactions at the same time?

| Reason | Explanation |
|---|---|
| **More work done** | While T1 waits for the disk, T2 can use the CPU |
| **Less waiting** | A small transaction doesn't wait behind a long report |

But mixing them can give wrong answers: [dirty reads, lost updates and others](04_transactions_acid_isolation.md). So we need a way to say **which mixtures are safe**.

## 2. Schedule

A **schedule** is the order in which the operations of several transactions run. `R1(A)` means T1 reads A. `W2(A)` means T2 writes A.

T1 moves 100 from A to B. T2 moves 10% of A to B. Start: A = 1000, B = 500, total 1500.

### Serial: one after the other. Always correct

| T1 | T2 | A | B |
|---|---|---|---|
| R(A) A = A − 100 W(A) | | 900 | 500 |
| R(B) B = B + 100 W(B) | | 900 | 600 |
| | R(A) t = 90, A = A − t W(A) | 810 | 600 |
| | R(B) B = B + t W(B) | 810 | 690 |

Total 1500 ✅

### Mixed but correct: same result as the serial one

| T1 | T2 | A | B |
|---|---|---|---|
| R(A) A = A − 100 W(A) | | 900 | 500 |
| | R(A) t = 90, A = A − t W(A) | 810 | 500 |
| R(B) B = B + 100 W(B) | | 810 | 600 |
| | R(B) B = B + t W(B) | 810 | 690 |

Total 1500 ✅. This is a **serializable** schedule.

### Mixed and wrong

| T1 | T2 | A on disk | B on disk |
|---|---|---|---|
| R(A) → 1000, A = 900 (not written yet) | | 1000 | 500 |
| | R(A) → 1000, t = 100, A = 900, W(A) | 900 | 500 |
| W(A) writes 900 | | 900 | 500 |
| R(B) B = B + 100 W(B) | | 900 | 600 |
| | R(B) B = B + t W(B) | 900 | 700 |

Total 1600 ❌. We created 100 rupees from nothing, because T2 read A before T1 wrote it.

**Serializable = the result is the same as some serial order.**

## 3. Conflict serializability

Two operations **conflict** if all three are true:

1. They belong to **different transactions**.
2. They use the **same item**.
3. At least one of them is a **write**.

| Pair | Conflict? |
|---|---|
| R1(A), R2(A) | No. Two reads never disturb each other |
| R1(A), W2(A) | Yes |
| W1(A), R2(A) | Yes |
| W1(A), W2(A) | Yes |
| W1(A), W2(B) | No. Different items |

You may swap neighbours that **don't** conflict. If you can turn the schedule into a serial one by such swaps, it is **conflict serializable**.

### The easy test: precedence graph

1. One circle for each transaction.
2. For every conflict where Ti's operation comes **first**, draw an arrow Ti → Tj.
3. **No cycle → conflict serializable.** Follow the arrows to get the serial order. **Cycle → not.**

### Example 1: safe

`R1(A) W1(A) R2(A) W2(A) R1(B) W1(B) R2(B) W2(B)`

```mermaid
flowchart LR
    T1((T1)) -->|A and B| T2((T2))
```

No cycle. Same as **T1, then T2**. (This is the correct mixture in section 2.)

### Example 2: not safe (the lost update)

`R1(A) R2(A) W1(A) W2(A)`

| Conflict | Arrow |
|---|---|
| R1(A) before W2(A) | T1 → T2 |
| R2(A) before W1(A) | T2 → T1 |

```mermaid
flowchart LR
    T1((T1)) --> T2((T2))
    T2 --> T1
```

A cycle, so it is **not** serializable.

### Example 3: three transactions, safe

`R1(A) R2(B) W3(A) R3(B) W2(B) W1(C)`

| Conflict | Arrow |
|---|---|
| R1(A) before W3(A) | T1 → T3 |
| R3(B) before W2(B) | T3 → T2 |

```mermaid
flowchart LR
    T1((T1)) --> T3((T3)) --> T2((T2))
```

No cycle. Same as **T1, T3, T2**.

### Example 4: three transactions, not safe

`R1(A) W2(A) R2(B) W3(B) R3(C) W1(C)`

T1 → T2 (A), T2 → T3 (B), T3 → T1 (C). A cycle of three.

## 4. View serializability

A weaker test. A schedule is view serializable if, compared with some serial schedule:

1. The same transaction reads the **starting value** of each item.
2. Every read gets its value from the **same writer**.
3. The same transaction does the **last write** of each item.

**Example:** `R1(A) W2(A) W1(A) W3(A)`

- Precedence graph: T1 → T2 and T2 → T1, so it is **not** conflict serializable.
- But T1 reads the starting value, and T3 writes last, exactly as in T1, T2, T3. So it **is** view serializable.
- The writes of T2 and T1 are **blind writes**: written without reading first, and then overwritten by T3.

| | Conflict | View |
|---|---|---|
| Test | Precedence graph, fast | Very hard (NP-complete) |
| Which is bigger? | Smaller group | Contains all conflict-serializable ones, and more |
| Used in real databases | Yes, as the basis | No |

## 5. Recoverable, cascadeless and strict schedules

Serializable means "correct if nobody fails". But what if a transaction **aborts**?

| Type | Rule | Example |
|---|---|---|
| **Not recoverable** ❌ | T2 read T1's data and committed first | `W1(A) R2(A) commit2 abort1`. T2 used wrong data and can't be undone |
| **Recoverable** | T2 commits only **after** the T1 it read from | `W1(A) R2(A) commit1 commit2` |
| **Cascadeless** | Read only **committed** data | `W1(A) commit1 R2(A)` |
| **Strict** | Read **or write** only after the last writer has finished | `W1(A) commit1 W2(A)` |

**Cascading rollback:** T1 aborts → T2 read from T1, so it must abort → T3 read from T2, so it must abort too. Cascadeless schedules avoid this.

```text
strict  ⊂  cascadeless  ⊂  recoverable
```

Real databases use **strict** schedules, because undo is simple: put back the old value.

## Scenario
**"A salary report runs for 10 minutes. During that time HR updates salaries. The total on the report doesn't match any moment of the day. Why?"**

- The report read some rows **before** the update and others **after** it. No serial order gives that total, so the schedule is **not serializable**.
- **Bad fix:** lock the whole table for 10 minutes. HR can't work.
- **Good fix:** run the report in one REPEATABLE READ transaction. It reads one **snapshot**, as if it ran alone at 10:00.
- **Even better:** run it on a read replica, so the main server is not slowed down.

## Say this in the interview
> "A schedule is the order in which operations of concurrent transactions run. A serial schedule is always correct but slow. A serializable schedule runs them together but gives the same result as some serial order. To test it, I draw a precedence graph: an arrow from Ti to Tj when an operation of Ti conflicts with a later one of Tj, meaning same item and at least one write. If there is no cycle, it's conflict serializable. Databases don't draw this graph for every query. They use protocols such as two-phase locking that guarantee it."

## Questions
1. **Serial vs serializable?** One after another vs mixed with the same result.
2. **When do two operations conflict?** Different transactions, same item, at least one write.
3. **How do you test conflict serializability?** Precedence graph with no cycle.
4. **Conflict vs view serializability?** Every conflict-serializable schedule is also view serializable, but not the reverse. The difference comes from blind writes.
5. **What is a recoverable schedule?** A transaction commits only after the ones it read from.
6. **What is a cascading rollback?** One abort forces others to abort, because they read its data.
7. **Which kind do real databases use?** Strict schedules.
