# 07 – Concurrency (Advanced)

## 1. The three problems of shared data

| Problem | What goes wrong | Fix |
|---|---|---|
| **Atomicity** | `count++` is three steps; threads interleave | `synchronized`, `AtomicInteger`, locks |
| **Visibility** | One thread's change sits in its CPU cache; another thread never sees it | `volatile`, `synchronized`, atomics |
| **Ordering** | The compiler/CPU may reorder instructions | `volatile` / `synchronized` create "happens-before" rules |

## 2. `volatile`
- Every read comes from main memory and every write goes to main memory, so all threads **see the latest value**.
- Stops reordering around it (used in double-checked locking Singleton).
- Does **not** make compound actions atomic: `volatile int count; count++` is still unsafe.

```java
public class VolatileFlag {
    private static volatile boolean running = true;   // without volatile, the loop might never stop

    public static void main(String[] args) throws InterruptedException {
        Thread worker = new Thread(() -> {
            long loops = 0;
            while (running) loops++;
            System.out.println("worker stopped");
        });
        worker.start();
        Thread.sleep(100);
        running = false;                                // seen by the worker immediately
        worker.join();
        System.out.println("main done");
    }
}
```

Output:

```text
worker stopped
main done
```

**Use `volatile` for:** a stop flag, a "config reloaded" flag, a reference that is published once. **Not for:** counters, check-then-act.

## 3. Atomic classes and CAS
`AtomicInteger`, `AtomicLong`, `AtomicReference`, `LongAdder` use **CAS (compare-and-swap)**: "set it to 6 **only if** it is still 5; otherwise read again and retry". No lock, no blocking.

```java
import java.util.concurrent.atomic.AtomicInteger;

public class AtomicDemo {
    public static void main(String[] args) throws InterruptedException {
        AtomicInteger count = new AtomicInteger();
        Runnable task = () -> { for (int i = 0; i < 100_000; i++) count.incrementAndGet(); };
        Thread a = new Thread(task), b = new Thread(task);
        a.start(); b.start();
        a.join(); b.join();
        System.out.println(count.get());
    }
}
```

Output:

```text
200000
```

Under very heavy contention, `LongAdder` is faster than `AtomicLong` (it spreads the count over several cells).

## 4. Locks: `ReentrantLock` vs `synchronized`

| | `synchronized` | `ReentrantLock` |
|---|---|---|
| Unlock | Automatic | You must `unlock()` in `finally` |
| Try without waiting | No | `tryLock()` / `tryLock(time)` |
| Interruptible wait | No | `lockInterruptibly()` |
| Fairness (first come, first served) | No | `new ReentrantLock(true)` |
| Many conditions | One (`wait`/`notify`) | Many `Condition` objects |
| Use | Simple cases (most code) | When you need the extras |

```java
import java.util.concurrent.locks.ReentrantLock;

class BankAccount {
    private final ReentrantLock lock = new ReentrantLock();
    private int balance = 100;

    boolean withdraw(int amount) {
        lock.lock();
        try {
            if (balance < amount) return false;     // check-then-act is safe inside the lock
            balance -= amount;
            return true;
        } finally {
            lock.unlock();                          // always in finally
        }
    }
    int balance() { return balance; }
}

public class LockDemo {
    public static void main(String[] args) throws InterruptedException {
        BankAccount acc = new BankAccount();
        Thread[] people = new Thread[5];
        for (int i = 0; i < 5; i++) {
            people[i] = new Thread(() -> acc.withdraw(30));
            people[i].start();
        }
        for (Thread t : people) t.join();
        System.out.println("balance = " + acc.balance());   // only 3 of 5 can succeed
    }
}
```

Output:

```text
balance = 10
```

**`ReadWriteLock`:** many readers at once, or one writer. Good for read-heavy caches. **`StampedLock`** (Java 8) adds optimistic reads.

## 5. Deadlock

```mermaid
flowchart LR
    T1[Thread 1] -- holds --> A((Lock A))
    T1 -. waits for .-> B((Lock B))
    T2[Thread 2] -- holds --> B
    T2 -. waits for .-> A
```

**Four conditions (all must hold):** mutual exclusion, hold and wait, no preemption, circular wait.

```java
public class DeadlockFixed {
    static final Object lockA = new Object();
    static final Object lockB = new Object();

    // Deadlock version: thread 1 takes A then B, thread 2 takes B then A.
    // Fix: every thread takes the locks in the SAME order (A, then B).
    static void transfer(String who) {
        synchronized (lockA) {
            synchronized (lockB) {
                System.out.println(who + " finished");
            }
        }
    }

    public static void main(String[] args) throws InterruptedException {
        Thread t1 = new Thread(() -> transfer("t1"));
        Thread t2 = new Thread(() -> transfer("t2"));
        t1.start(); t1.join();
        t2.start(); t2.join();
        System.out.println("no deadlock");
    }
}
```

Output:

```text
t1 finished
t2 finished
no deadlock
```

**How to avoid deadlock:**
1. **Lock ordering:** always take locks in one global order (for bank transfers: lock the account with the smaller ID first).
2. **Timeouts:** `tryLock(1, SECONDS)`; if it fails, release what you hold and retry.
3. Hold locks for the **shortest** time; never call unknown code while holding a lock.
4. Use higher-level tools (`ConcurrentHashMap`, `BlockingQueue`) instead of your own locks.

**How to detect it:** take a thread dump (`jstack <pid>` or `jcmd <pid> Thread.print`); the JVM prints "Found one Java-level deadlock" with both threads.

**Livelock:** threads keep reacting to each other and never progress (two people stepping aside in a corridor). **Starvation:** a thread never gets CPU or a lock because others always win.

## 6. Thread pools and `ExecutorService`
Creating a thread per task is expensive and unlimited threads crash the machine. A **pool** reuses a fixed set of threads that pull tasks from a queue.

```mermaid
flowchart LR
    S[submit task] --> Q[(Task queue)]
    Q --> W1[Worker 1]
    Q --> W2[Worker 2]
    Q --> W3[Worker 3]
```

| Factory | Behaviour | Danger |
|---|---|---|
| `newFixedThreadPool(n)` | n threads, unbounded queue | Queue can grow until OutOfMemory |
| `newCachedThreadPool()` | Creates threads as needed, reuses idle ones | Can create thousands of threads |
| `newSingleThreadExecutor()` | One thread, tasks run in order | — |
| `newScheduledThreadPool(n)` | Delayed / repeating tasks | — |
| `newVirtualThreadPerTaskExecutor()` (Java 21) | A cheap virtual thread per task | Don't use for CPU-heavy work |

In production, create a `ThreadPoolExecutor` yourself with a **bounded queue** and a rejection policy:
`new ThreadPoolExecutor(core, max, keepAlive, unit, new ArrayBlockingQueue<>(100), new CallerRunsPolicy())`.

**How many threads?** CPU-bound work: about the number of cores. I/O-bound work (DB, HTTP): more, roughly `cores × (1 + wait time / compute time)`.

**Shutdown:** `shutdown()` finishes queued tasks then stops; `shutdownNow()` interrupts running ones and returns the queued list; then `awaitTermination(...)`.

## 7. `CompletableFuture`: run things in parallel and combine

```java
import java.util.concurrent.CompletableFuture;

public class ParallelCalls {
    static String fetch(String what, int ms) {
        try { Thread.sleep(ms); } catch (InterruptedException e) { Thread.currentThread().interrupt(); }
        return what;
    }

    public static void main(String[] args) {
        long start = System.currentTimeMillis();
        CompletableFuture<String> user = CompletableFuture.supplyAsync(() -> fetch("user", 300));
        CompletableFuture<String> orders = CompletableFuture.supplyAsync(() -> fetch("orders", 300));

        String page = user.thenCombine(orders, (u, o) -> u + " + " + o)
                          .exceptionally(ex -> "fallback page")
                          .join();
        long took = System.currentTimeMillis() - start;
        System.out.println(page);
        System.out.println("parallel (under 550 ms): " + (took < 550));
    }
}
```

Output:

```text
user + orders
parallel (under 550 ms): true
```

Two 300 ms calls finished in about 300 ms, not 600. Useful methods: `thenApply` (map), `thenCompose` (chain another async call), `thenCombine` (join two), `allOf` (wait for many), `exceptionally` / `handle` (errors).

## 8. Other tools you should be able to name

| Tool | One-line use |
|---|---|
| `CountDownLatch(n)` | Wait until n tasks call `countDown()` (start the app after 3 services are ready) |
| `CyclicBarrier(n)` | n threads wait for each other at a point, then all continue; reusable |
| `Semaphore(n)` | At most n threads at a time (limit DB connections to 10) |
| `BlockingQueue` | Producer–consumer without `wait`/`notify` |
| `ConcurrentHashMap` | Thread-safe map; use `compute`, `merge`, `putIfAbsent` for atomic updates |
| `CopyOnWriteArrayList` | Read-mostly lists (listener lists) |
| `ThreadLocal<T>` | Each thread gets its own copy (a `SimpleDateFormat`, the current user in a web request). Call `remove()` in thread pools or it leaks |
| `ForkJoinPool` | Split a big task into smaller ones (work stealing); used by parallel streams |

## 9. Virtual threads (Java 21)
- Normal ("platform") threads are OS threads: ~1 MB stack each, so a few thousand at most.
- **Virtual threads** are managed by the JVM; millions are possible. When one blocks on I/O, the JVM parks it and uses the carrier OS thread for another.
- Great for servers that spend most time **waiting** (one virtual thread per request). No help for CPU-heavy work.
- `Thread.ofVirtual().start(task)` or `Executors.newVirtualThreadPerTaskExecutor()`.

## 10. Interview questions
1. **`volatile` vs `synchronized`?** `volatile` gives visibility only. `synchronized` gives visibility **and** atomicity (mutual exclusion).
2. **`volatile` vs `AtomicInteger`?** Atomic gives atomic read-modify-write (`incrementAndGet`) with CAS; `volatile` doesn't.
3. **What is CAS?** A CPU instruction: update a value only if it still equals the expected old value. Basis of lock-free classes. **ABA problem:** value changes A→B→A and CAS doesn't notice; fix with a version stamp (`AtomicStampedReference`).
4. **`submit()` vs `execute()`?** `execute(Runnable)` returns nothing and exceptions go to the thread's handler. `submit()` returns a `Future`; exceptions are stored inside it and appear on `get()`.
5. **`Future` vs `CompletableFuture`?** `Future.get()` blocks and can't be chained. `CompletableFuture` can be chained, combined and completed manually.
6. **What happens if a thread in a pool throws?** With `execute`, that worker dies and the pool makes a new one. With `submit`, the exception is captured in the `Future`.
7. **Parallel stream: when?** Large data, CPU-bound, stateless operations, and no shared mutable state. It uses the common ForkJoinPool.
8. **How is ConcurrentHashMap's `size()` accurate?** It sums counter cells (like `LongAdder`); under concurrent updates it's an estimate at that moment.
9. **What is a race condition vs a data race?** Race condition: the result depends on timing (check-then-act). Data race: two threads access the same variable without synchronisation and at least one writes.
10. **What is "happens-before"?** A Java Memory Model rule that guarantees one action's effects are visible to another: unlock → later lock of the same monitor, volatile write → later read, `start()` → actions in the new thread, actions in a thread → `join()` returning.
