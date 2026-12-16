# 06 – Multithreading Basics

## 1. Process vs thread

```mermaid
flowchart LR
    subgraph P1["Process: your Java app (own memory)"]
        H[(Heap: shared objects)]
        T1[Thread main<br/>own stack] --> H
        T2[Thread worker-1<br/>own stack] --> H
        T3[Thread worker-2<br/>own stack] --> H
    end
    subgraph P2["Process: Chrome (separate memory)"]
        X[...]
    end
```

| | Process | Thread |
|---|---|---|
| What | A running program | A path of execution **inside** a process |
| Memory | Own, isolated | Shares the heap with other threads of the process; own stack |
| Creation cost | Heavy | Light |
| Communication | IPC (pipes, sockets) — slow | Shared objects — fast but needs care |
| One crashes | Others unaffected | Can bring the whole process down |

**Why threads?** Use multiple CPU cores, keep a UI or server responsive while waiting for I/O (DB, network, files).

**Concurrency vs parallelism:** concurrency = dealing with many tasks by switching between them (even on one core). Parallelism = really running at the same time on many cores.

## 2. Thread lifecycle

```mermaid
stateDiagram-v2
    [*] --> NEW : new Thread()
    NEW --> RUNNABLE : start()
    RUNNABLE --> BLOCKED : waiting for a synchronized lock
    BLOCKED --> RUNNABLE : got the lock
    RUNNABLE --> WAITING : wait() / join() / park
    WAITING --> RUNNABLE : notify() / thread ended
    RUNNABLE --> TIMED_WAITING : sleep(ms) / wait(ms)
    TIMED_WAITING --> RUNNABLE : time over / notify
    RUNNABLE --> TERMINATED : run() finished
    TERMINATED --> [*]
```

These are the six values of `Thread.State`. "Running" is not a separate Java state; it's part of `RUNNABLE`.

## 3. Three ways to create a thread

```java
import java.util.concurrent.Callable;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Future;

class Worker extends Thread {                        // 1. extend Thread
    @Override public void run() { System.out.println("1. extends Thread"); }
}

public class CreateThreads {
    public static void main(String[] args) throws Exception {
        Thread a = new Worker();
        a.start();
        a.join();

        Runnable job = () -> System.out.println("2. Runnable (no result)");   // 2. Runnable
        Thread b = new Thread(job);
        b.start();
        b.join();

        Callable<Integer> sum = () -> 10 + 20;       // 3. Callable: returns a value, can throw
        ExecutorService pool = Executors.newSingleThreadExecutor();
        Future<Integer> result = pool.submit(sum);
        System.out.println("3. Callable result = " + result.get());   // get() waits
        pool.shutdown();
    }
}
```

Output:

```text
1. extends Thread
2. Runnable (no result)
3. Callable result = 30
```

| | `Runnable` | `Callable<V>` |
|---|---|---|
| Method | `void run()` | `V call() throws Exception` |
| Returns a value | No | Yes, through a `Future` |
| Checked exceptions | Can't throw | Can throw |

Prefer `Runnable`/`Callable` + an `ExecutorService` over `extends Thread`: you keep inheritance free and reuse threads.

## 4. Important methods

| Method | What it does | Releases the lock? |
|---|---|---|
| `start()` | Creates a new thread that calls `run()` | — |
| `run()` | Just a normal method call **in the current thread** | — |
| `sleep(ms)` | Pause this thread (static method of `Thread`) | **No** |
| `wait()` | Wait until `notify()`; must hold the object's lock | **Yes** |
| `join()` | Wait for another thread to finish | — |
| `yield()` | Hint: let others run (rarely used) | No |
| `interrupt()` | Ask a thread to stop; wakes it from sleep/wait with `InterruptedException` | — |
| `setDaemon(true)` | Background thread; the JVM exits without waiting for it (before `start()`) | — |

**Calling `start()` twice?** `IllegalThreadStateException`.

## 5. Race condition and `synchronized`

```java
public class RaceDemo {
    static int unsafeCount = 0;
    static int safeCount = 0;
    static final Object lock = new Object();

    public static void main(String[] args) throws InterruptedException {
        Runnable task = () -> {
            for (int i = 0; i < 100_000; i++) {
                unsafeCount++;                       // read, add, write: not atomic
                synchronized (lock) { safeCount++; } // one thread at a time
            }
        };
        Thread t1 = new Thread(task), t2 = new Thread(task);
        t1.start(); t2.start();
        t1.join(); t2.join();
        System.out.println("safe   = " + safeCount);
        System.out.println("unsafe = " + unsafeCount + " (usually less than 200000)");
    }
}
```

Output (the unsafe number changes every run):

```plaintext
safe   = 200000
unsafe = 137482 (usually less than 200000)
```

```mermaid
sequenceDiagram
    participant T1 as Thread 1
    participant C as count (=5)
    participant T2 as Thread 2
    T1->>C: read 5
    T2->>C: read 5
    T1->>C: write 6
    T2->>C: write 6
    Note over C: two increments, but count is 6, not 7
```

### What `synchronized` locks

| You write | Lock used |
|---|---|
| `synchronized void m()` | `this` (the object) |
| `static synchronized void m()` | The `Class` object (`Counter.class`) |
| `synchronized (obj) { ... }` | `obj` — lock only the lines that need it |

- `synchronized` is **reentrant**: a thread that holds a lock can enter another `synchronized` method on the same lock.
- It also makes changes **visible** to the next thread that takes the same lock.
- Two threads calling a `synchronized` instance method on **two different objects** do **not** block each other.

## 6. `wait()` / `notify()`: producer–consumer

```java
import java.util.LinkedList;
import java.util.Queue;

class Buffer {
    private final Queue<Integer> items = new LinkedList<>();
    private final int capacity = 2;

    synchronized void produce(int value) throws InterruptedException {
        while (items.size() == capacity) wait();     // full: wait (releases the lock)
        items.add(value);
        System.out.println("produced " + value);
        notifyAll();                                  // wake the consumer
    }

    synchronized int consume() throws InterruptedException {
        while (items.isEmpty()) wait();               // empty: wait
        int v = items.poll();
        System.out.println("consumed " + v);
        notifyAll();                                  // wake the producer
        return v;
    }
}

public class ProducerConsumer {
    public static void main(String[] args) throws InterruptedException {
        Buffer buffer = new Buffer();
        Thread producer = new Thread(() -> {
            try { for (int i = 1; i <= 5; i++) buffer.produce(i); }
            catch (InterruptedException e) { Thread.currentThread().interrupt(); }
        });
        Thread consumer = new Thread(() -> {
            try { for (int i = 1; i <= 5; i++) buffer.consume(); }
            catch (InterruptedException e) { Thread.currentThread().interrupt(); }
        });
        producer.start(); consumer.start();
        producer.join(); consumer.join();
        System.out.println("done");
    }
}
```

One possible output (the interleaving changes, but every item is consumed after it's produced and the buffer never holds more than 2):

```plaintext
produced 1
produced 2
consumed 1
consumed 2
produced 3
produced 4
consumed 3
consumed 4
produced 5
consumed 5
done
```

Rules to say in the interview:
1. Call `wait`/`notify` only while holding that object's lock, or you get `IllegalMonitorStateException`.
2. Always `wait()` inside a **`while`** loop, not an `if`: threads can wake up spuriously, or another thread may have taken the item first.
3. Prefer `notifyAll()` unless you're sure only one waiter type exists.
4. In real code use a `BlockingQueue` (`ArrayBlockingQueue.put()` / `take()`), which does all this for you.

## 7. Interview questions
1. **`sleep()` vs `wait()`?** `sleep` is on `Thread`, keeps the lock, wakes after the time. `wait` is on `Object`, releases the lock, wakes on `notify` (or timeout), must be in `synchronized`.
2. **Why are `wait`/`notify` in `Object`, not `Thread`?** Because threads wait on a **lock**, and any object can be a lock.
3. **`notify()` vs `notifyAll()`?** Wakes one random waiting thread vs all of them (they then compete for the lock).
4. **What is a daemon thread?** A background helper (like the GC). The JVM stops when only daemon threads are left.
5. **What is thread priority?** 1–10 (`Thread.MIN_PRIORITY`..`MAX_PRIORITY`); only a hint to the OS scheduler — never rely on it.
6. **Can we start a thread twice?** No, `IllegalThreadStateException`.
7. **What is a thread-safe class?** One that behaves correctly when used by many threads at once without extra locking by the caller (`ConcurrentHashMap`, `AtomicInteger`, immutable classes).
8. **How do you stop a thread?** Not with `stop()` (deprecated, unsafe). Use `interrupt()` and have the thread check `isInterrupted()`, or a `volatile boolean running` flag.
9. **What does `join()` do?** The current thread waits until the other thread finishes. `t.join(1000)` waits at most 1 s.
10. **What is the main thread?** The thread the JVM creates to run `main()`. Other threads can keep the JVM alive after it ends (unless they're daemons).
