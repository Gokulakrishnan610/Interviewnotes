# 08 – Garbage Collection and Memory

## 1. What is garbage collection?
The JVM finds objects that **no live code can reach any more** and frees their memory automatically. You never call `free()` or `delete` as in C/C++.

**When is an object eligible for GC?** When there is no chain of references to it from a **GC root**.

```mermaid
flowchart LR
    subgraph Roots["GC roots"]
        R1[Local variables<br/>on thread stacks]
        R2[Static fields]
        R3[Active threads]
        R4[JNI references]
    end
    R1 --> A[Order]
    A --> B[Customer]
    R2 --> C[Cache]
    D[Old cart] --> E[Old item]
    style D stroke-dasharray: 5 5
    style E stroke-dasharray: 5 5
```

`Old cart` and `Old item` point at each other, but nothing from a root reaches them, so **both** are garbage. (This is why Java's GC handles **circular references**; simple reference counting can't.)

Ways an object becomes unreachable:
```java
Student s = new Student();   s = null;              // 1. reference set to null
Student a = new Student();   a = new Student();     // 2. reference re-pointed: the first object is garbage
void m() { Student t = new Student(); }             // 3. local variable goes out of scope when m() returns
```

## 2. Generational heap

**Weak generational hypothesis:** most objects die young (request objects, temporary strings). So the heap is split and the young part is cleaned often and cheaply.

```mermaid
flowchart LR
    subgraph Young["Young generation (small, cleaned often: minor GC)"]
        E[Eden<br/>new objects]
        S0[Survivor S0]
        S1[Survivor S1]
    end
    subgraph Old["Old generation (big, cleaned rarely: major GC)"]
        O[Long-lived objects<br/>caches, sessions, pools]
    end
    E -->|survives a GC| S0
    S0 <-->|copied back and forth,<br/>age +1 each time| S1
    S1 -->|"age > threshold (e.g. 15)"| O
```

1. New objects go to **Eden**.
2. Eden fills → **minor GC**: live objects are copied to a survivor space; Eden is wiped in one go (very fast, since most are dead).
3. Objects that survive many minor GCs are **promoted** to the old generation.
4. Old generation fills → **major / full GC**: slower, may pause the app longer.
5. Very large objects (big arrays) may go straight to the old generation.

## 3. How collectors work: mark, sweep, compact

| Step | What happens |
|---|---|
| **Mark** | Start from the GC roots and mark every reachable object |
| **Sweep** | Free everything not marked |
| **Compact** | Slide live objects together to remove holes (fragmentation) |
| **Copy** (young gen) | Copy live objects to an empty space instead; dead ones are dropped for free |

**Stop-the-world (STW) pause:** the time all application threads are paused for GC. Modern collectors keep it short by doing most work **concurrently**.

## 4. The collectors

| Collector | Flag | Idea | Good for |
|---|---|---|---|
| Serial | `-XX:+UseSerialGC` | One thread, stops the world | Small apps, tiny containers |
| Parallel | `-XX:+UseParallelGC` | Many GC threads, stops the world | Batch jobs: maximum throughput |
| **G1** (default since Java 9) | `-XX:+UseG1GC` | Heap in many equal **regions**; collects the regions with the most garbage first; aims for a pause target (`-XX:MaxGCPauseMillis=200`) | Most server apps |
| **ZGC** | `-XX:+UseZGC` | Almost everything concurrent; pauses **under 1 ms** even with huge heaps (generational since Java 21) | Low-latency, big heaps |
| Shenandoah | `-XX:+UseShenandoahGC` | Concurrent compaction, low pauses | Low latency (OpenJDK builds) |
| CMS | — | Old low-pause collector, **removed in Java 14** | — |

## 5. Can we force GC?
`System.gc()` (or `Runtime.getRuntime().gc()`) only **requests** a GC; the JVM may ignore it. Never use it to "fix" memory problems in production.

```java
public class GcDemo {
    public static void main(String[] args) {
        Runtime rt = Runtime.getRuntime();
        byte[][] junk = new byte[50][];
        for (int i = 0; i < 50; i++) junk[i] = new byte[1024 * 1024];   // ~50 MB
        long before = rt.totalMemory() - rt.freeMemory();
        junk = null;                                                       // now unreachable
        System.gc();                                                       // only a request
        long after = rt.totalMemory() - rt.freeMemory();
        System.out.println("memory went down: " + (after < before));
        System.out.println("max heap (MB) > 0: " + (rt.maxMemory() / (1024 * 1024) > 0));
    }
}
```

Output (usually; the JVM is allowed to ignore `System.gc()`):

```plaintext
memory went down: true
max heap (MB) > 0: true
```

## 6. Reference types

| Type | Collected when | Use |
|---|---|---|
| **Strong** (`Obj o = new Obj()`) | Never, while reachable | Normal code |
| **Soft** (`SoftReference`) | Only when memory is **low** | Memory-sensitive caches |
| **Weak** (`WeakReference`) | At the **next GC** if only weakly reachable | `WeakHashMap` (keys vanish when unused elsewhere), listener lists |
| **Phantom** (`PhantomReference`) | After finalisation; `get()` always returns null | Cleanup actions (`Cleaner` API) instead of `finalize()` |

## 7. Memory leaks in Java (yes, they exist)
A leak in Java = objects that are **still reachable but never used again**, so the GC can't free them.

| Leak | Example | Fix |
|---|---|---|
| Static collections that only grow | `static List<Order> history` that's never cleared | Bound it, evict, or don't keep it |
| Caches without eviction | `HashMap` used as a cache | LRU / Caffeine / `WeakHashMap` / TTL |
| Listeners never removed | Observers registered and forgotten | Unsubscribe; weak listeners |
| `ThreadLocal` in thread pools | Pool threads live forever, so their ThreadLocal values do too | `remove()` in `finally` |
| Unclosed resources | Connections, streams, `ResultSet` | try-with-resources |
| Mutable keys in HashMap | Key's hash changes; entry can't be removed | Immutable keys |
| Inner class holding outer | Non-static inner/anonymous class keeps the outer object alive | Static nested class |

## 8. OutOfMemoryError types and what they mean

| Message | Cause | First thing to check |
|---|---|---|
| `Java heap space` | Heap full of live objects | Heap dump: what holds the most memory? Leak or just too small `-Xmx`? |
| `GC overhead limit exceeded` | JVM spends >98% of time in GC and frees <2% | Almost always a leak |
| `Metaspace` | Too many classes (classloader leak in app servers, heavy proxies) | Redeploys, dynamic class generation |
| `unable to create native thread` | Too many threads | Thread pools; unbounded `newCachedThreadPool` |
| `Requested array size exceeds VM limit` | Array bigger than allowed | The code creating the array |
| `Direct buffer memory` | Off-heap NIO buffers | `-XX:MaxDirectMemorySize`, buffer leaks |

## 9. Tools to diagnose (say these names in interviews)

| Tool | Use |
|---|---|
| `jps` | List Java process IDs |
| `jstat -gc <pid> 1000` | GC statistics every second |
| `jmap -dump:live,format=b,file=heap.hprof <pid>` / `jcmd <pid> GC.heap_dump` | Heap dump |
| `-XX:+HeapDumpOnOutOfMemoryError` | Write a dump automatically when OOM happens |
| `jstack <pid>` / `jcmd <pid> Thread.print` | Thread dump (deadlocks, stuck threads) |
| Eclipse MAT, VisualVM, JDK Mission Control + Flight Recorder | Analyse dumps and profile |
| `-Xlog:gc*` | GC logging (Java 9+) |

## 10. Interview questions
1. **Who runs GC?** Daemon threads inside the JVM.
2. **Can an object be collected while a method still has a local reference to it?** Not if the variable is still used later; the JIT may consider it dead after the last use.
3. **Is `finalize()` guaranteed to run?** No, and it's deprecated (Java 9) for removal. Use try-with-resources or `Cleaner`.
4. **Minor vs major vs full GC?** Minor: young generation. Major: old generation. Full: whole heap (+ metaspace), the most expensive.
5. **Why is the young generation collected with copying?** Most objects are dead, so copying the few live ones is cheaper than sweeping many dead ones, and it leaves no fragmentation.
6. **What is a stop-the-world pause and why does it matter?** All app threads stop. In a web server, long pauses become slow requests or timeouts.
7. **Throughput vs latency?** Throughput: % of time doing real work (Parallel GC is best). Latency: how long single pauses are (ZGC/Shenandoah are best). G1 balances both.
8. **Does setting an object to `null` free memory immediately?** No. It only makes it **eligible**; GC frees it later.
9. **What is `String` deduplication?** G1 option (`-XX:+UseStringDeduplication`) that makes equal strings share one `byte[]`.
10. **Heap vs stack: which is faster and why?** Stack: allocation is moving a pointer and freeing is automatic on return. Heap allocation is also fast (thread-local allocation buffers), but objects need GC to be freed.
