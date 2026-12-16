# 12 – Scenario Questions

Scenario questions check if you can **use** what you know. Answer in this shape:

1. **Clarify** one or two facts ("Is it slow for all users or one API?").
2. **Find the cause** step by step, saying which tool you'd use.
3. **Fix** it, and say the **trade-off**.
4. **Prevent** it next time (monitoring, a test, a limit).

---

### 1. "Your Java service's memory keeps growing and it crashes with OutOfMemoryError every 2 days. What do you do?"
- **Confirm it's a leak:** watch heap after each full GC (`jstat -gc`, or a dashboard). If the floor keeps rising, it's a leak; if it's flat but high, the heap is just too small.
- **Capture evidence:** start with `-XX:+HeapDumpOnOutOfMemoryError`, or take a dump with `jcmd <pid> GC.heap_dump`.
- **Analyse** in Eclipse MAT: "Leak suspects" and "Dominator tree" show which object holds the most memory (often a `static HashMap` or a cache).
- **Usual causes:** a cache with no eviction, a static list that only grows, listeners never removed, `ThreadLocal` not cleared in a thread pool, unclosed connections.
- **Fix:** bounded cache (LRU / TTL), `remove()` in `finally`, try-with-resources. **Prevent:** memory alerts, a load test before release.

### 2. "An API that took 200 ms now takes 5 seconds. How do you find out why?"
- Is it **all** requests or some? Since **when** — a deploy, more traffic, more data?
- Check the **layers**: application logs with timings → **database** (slow query log, `EXPLAIN` the query: missing index?) → external APIs (timeouts) → GC pauses (GC logs) → threads (`jstack`: are all threads waiting on the DB pool?).
- Common answers: a missing index after the table grew, an **N+1 query** problem (one query per row in a loop), connection pool exhausted, a lock held too long.
- Fix the root cause; add **caching** (Redis) only for data that's read often and changes rarely.

### 3. "Two threads update the same bank balance and sometimes money disappears. Why, and how do you fix it?"
- A **race condition**: `balance = balance - amount` is read-modify-write; two threads read the same old value.
- Fix in one JVM: `synchronized`, a `ReentrantLock`, or `AtomicLong` / `AtomicReference` with CAS.
- With **several servers**, Java locks don't help: use the **database** — a transaction with `SELECT ... FOR UPDATE`, or an atomic `UPDATE accounts SET balance = balance - 100 WHERE id = 1 AND balance >= 100` and check the row count. Optimistic locking with a `version` column is another option.

### 4. "Transfer money between account A and B. Two transfers A→B and B→A run at the same time and the app hangs."
- **Deadlock:** thread 1 locks A then waits for B; thread 2 locks B then waits for A.
- Confirm with a thread dump (`jstack` prints "Found one Java-level deadlock").
- Fix: **lock ordering** — always lock the account with the smaller ID first; or `tryLock` with a timeout and retry.

### 5. "You must call 3 slow services (user, orders, recommendations) to build one page. How do you make it fast?"
- They don't depend on each other, so call them **in parallel**: `CompletableFuture.supplyAsync(...)` for each, then `allOf(...)` / `thenCombine`.
- Use your **own** thread pool (not the common pool) sized for I/O, set **timeouts** (`orTimeout`), and a **fallback** (`exceptionally`) so the page still loads if recommendations fail.
- Total time ≈ the slowest call, not the sum. On Java 21, virtual threads make the simple blocking style scale too.

### 6. "Process a 10 GB CSV file (1 crore rows) and insert into the database."
- **Don't load it all into memory:** read line by line with `BufferedReader` / `Files.lines()` (a stream).
- **Batch inserts:** JDBC `addBatch()` / `executeBatch()` every 1,000 rows, inside a transaction per batch; turn off auto-commit.
- **Parallelise carefully:** a pool of workers each taking a chunk; DB connections limit how much helps.
- **Failures:** log bad rows to an error file instead of stopping; keep the last committed line number so you can **resume**.

### 7. "Your HashMap lookups suddenly return null for keys you just put in."
- The key object was **changed** after being put in (its `hashCode` changed), or the key class overrides `equals` but not `hashCode`.
- Fix: immutable keys (`String`, records), and override both methods together.

### 8. "Many threads read a configuration map and an admin thread reloads it once an hour."
- Read-heavy: build a **new** map and swap the reference: `volatile Map<String,String> config;` → `config = Map.copyOf(newValues);`. Readers never lock and always see a complete map.
- Alternatives: `ConcurrentHashMap`, or a `ReadWriteLock`.

### 9. "Design a thread-safe singleton for a DB connection pool."
- Simplest correct answers: an `enum` singleton, or the **Bill Pugh** holder class (lazy and thread-safe without `synchronized`). If asked for double-checked locking, the field must be `volatile`. See [Singleton](../../06_lld_design_patterns/02_singleton.md).
- In Spring you'd just make it a bean (singleton scope by default).

### 10. "A scheduled job runs on 3 servers and sends every email 3 times."
- Each server runs its own scheduler. Fix: run it on **one** node via a distributed lock (DB row lock, Redis `SET key NX EX`, ShedLock), or put jobs on a **queue** so each message is consumed once.
- Make sending **idempotent**: store "email sent for order 123" and skip if it already exists.

### 11. "Users get `ConcurrentModificationException` when you remove items while looping."
- Removing from an `ArrayList` inside a for-each loop. Use `iterator.remove()`, `list.removeIf(...)`, or collect the items to remove first. For lists shared across threads, `CopyOnWriteArrayList`.

### 12. "Your thread pool's queue keeps growing and requests time out."
- Tasks arrive faster than they finish: workers may be blocked (slow DB, a lock), or the pool is too small.
- Check a thread dump: what are the workers doing?
- Fix the slow dependency; use a **bounded** queue with a rejection policy (`CallerRunsPolicy` slows producers down) so the system degrades instead of crashing; add timeouts.

### 13. "Which collection would you use for...?"

| Need | Choice | Why |
|---|---|---|
| Fast lookup by ID | `HashMap` | O(1) average |
| Keep insertion order and fast lookup | `LinkedHashMap` | Linked + hashed |
| Leaderboard sorted by score | `TreeMap` / `PriorityQueue` | Sorted / always gives top item |
| Unique visitors | `HashSet` | No duplicates |
| Recent 100 searches, evict oldest | `LinkedHashMap` with `removeEldestEntry` | LRU in 5 lines |
| Task queue between threads | `ArrayBlockingQueue` | Blocks producers when full |
| Counter map used by many threads | `ConcurrentHashMap` + `merge(key, 1, Integer::sum)` | Atomic per key |
| Undo history | `ArrayDeque` as a stack | Fast push/pop |

### 14. "A user reports a NullPointerException in production. How do you handle it?"
- Read the stack trace (Java 14+ says exactly which variable was null). Reproduce with the same input.
- Fix the source: validate input at the boundary, return `Optional` / empty lists instead of `null`, use `Objects.requireNonNull` for required parameters.
- Add a test for that input so it can't come back.

### 15. "Your app starts slowly, and the first requests after a deploy are slow."
- **JIT warm-up** and class loading: the code runs in interpreted mode first. Plus cold caches and opening DB connections lazily.
- Fixes: warm-up requests before taking traffic, pre-fill the connection pool, Class Data Sharing (CDS); in some cases GraalVM native image.

---

## Answer template to remember
> "First I'd confirm **what** is happening with [metrics/logs]. Then I'd find **where** using [tool]. The usual causes are [2–3 causes]. I'd fix it by [fix], which costs [trade-off]. To stop it coming back I'd add [test/alert/limit]."
