# 13 – Rapid-Fire Revision (100 questions)

Read these the night before. Each answer is what you'd say in **one breath**.

## JVM and basics
1. **JDK vs JRE vs JVM?** Tools + runtime; libraries + JVM; runs bytecode.
2. **Platform independent?** Bytecode is; each OS has its own JVM.
3. **JIT?** Compiles hot bytecode to native code at run time.
4. **Class loaders?** Bootstrap, Platform, Application; parent-first delegation.
5. **Heap vs stack?** Objects, shared; method frames, one per thread.
6. **Metaspace?** Class metadata in native memory (replaced PermGen in Java 8).
7. **Pass by value or reference?** Always by value; for objects the reference is copied.
8. **Why is `main` static?** The JVM calls it without creating an object.
9. **Can `main` be overloaded?** Yes, but only `main(String[])` is the entry point.
10. **Default value of local variable?** None; must be assigned.

## Strings and keywords
11. **Why String immutable?** Pool, security, thread safety, cached hash.
12. **String pool location?** Heap (since Java 7).
13. **`new String("a")` objects?** Up to two.
14. **StringBuilder vs StringBuffer?** Not synchronized and faster vs synchronized.
15. **Integer cache range?** −128 to 127.
16. **`final` on a reference?** Reference can't change; object can.
17. **`static` block runs?** Once, when the class is first loaded.
18. **`transient`?** Skipped during serialization.
19. **`volatile`?** Visibility across threads, not atomicity.
20. **`finalize()`?** Deprecated; don't use.

## OOP
21. **Overloading vs overriding?** Compile time, different params; run time, same signature.
22. **Override static method?** No, it's hidden.
23. **Override private/final?** No.
24. **Covariant return?** Override may return a subclass type.
25. **Abstract class constructor?** Yes, runs for subclasses.
26. **Interface fields?** `public static final` only.
27. **Default method diamond?** Must override; call `X.super.m()`.
28. **Marker interface?** No methods: `Serializable`, `Cloneable`.
29. **equals/hashCode contract?** Equal objects → equal hash codes.
30. **Immutable class steps?** final class, private final fields, no setters, defensive copies.
31. **Composition over inheritance?** Flexible, swappable at run time, less coupling.
32. **Constructor chaining?** `this(...)` same class, `super(...)` parent; first line.
33. **Record?** Immutable data class with generated constructor, accessors, equals, hashCode, toString.
34. **Sealed class?** Restricts which classes may extend it (`permits`).
35. **`instanceof` pattern?** `if (o instanceof String s)` binds `s` (Java 16).

## Collections
36. **HashMap internals?** Array of buckets; hash → index; collisions in list → tree after 8.
37. **Load factor?** 0.75; resize doubles capacity.
38. **HashMap null key?** One allowed.
39. **ConcurrentHashMap null?** Not allowed.
40. **ConcurrentHashMap locking (Java 8)?** CAS + lock per bucket; lock-free reads.
41. **Hashtable?** Legacy, fully synchronized, no nulls.
42. **HashSet inside?** A HashMap with dummy values.
43. **TreeMap inside?** Red-black tree, sorted, O(log n).
44. **LinkedHashMap use?** Insertion/access order; LRU cache.
45. **ArrayList growth?** 1.5× when full; default 10.
46. **ArrayList vs LinkedList?** Fast index access vs cheap node insert; ArrayList almost always.
47. **Fail-fast?** Throws ConcurrentModificationException on structural change during iteration.
48. **Safe removal while looping?** `iterator.remove()` or `removeIf`.
49. **Comparable vs Comparator?** Natural order inside class vs many orders outside.
50. **PriorityQueue?** Min-heap; `poll()` gives smallest.

## Exceptions
51. **Checked vs unchecked?** Compiler-enforced vs RuntimeException.
52. **Error vs Exception?** JVM failure vs recoverable problem.
53. **finally skipped when?** `System.exit`, JVM crash.
54. **return in finally?** Overrides the try's return; avoid.
55. **try-with-resources?** Auto-closes `AutoCloseable`, reverse order.
56. **throw vs throws?** Throw one now vs declare in signature.
57. **Catch order?** Child before parent.
58. **Override with exceptions?** No new or broader checked exceptions.
59. **Custom exception?** Extend `Exception` (checked) or `RuntimeException`.
60. **Suppressed exception?** Exception from `close()` attached to the main one.

## Threads and concurrency
61. **Process vs thread?** Own memory vs shared heap, own stack.
62. **Create thread?** Extend Thread, Runnable, Callable + Executor.
63. **start vs run?** New thread vs normal call.
64. **sleep vs wait?** Keeps lock vs releases lock.
65. **wait/notify where?** Inside `synchronized` on the same object, in a `while` loop.
66. **Thread states?** NEW, RUNNABLE, BLOCKED, WAITING, TIMED_WAITING, TERMINATED.
67. **Daemon thread?** Background; JVM doesn't wait for it.
68. **Race condition?** Result depends on timing of threads.
69. **Deadlock conditions?** Mutual exclusion, hold-and-wait, no preemption, circular wait.
70. **Avoid deadlock?** Lock ordering, timeouts, fewer locks.
71. **AtomicInteger?** Lock-free CAS updates.
72. **ReentrantLock extras?** tryLock, fairness, interruptible, conditions.
73. **ExecutorService why?** Reuse threads, limit concurrency, queue tasks.
74. **submit vs execute?** Returns Future vs nothing.
75. **CompletableFuture?** Async, chainable, combinable futures.
76. **CountDownLatch?** Wait for N events.
77. **Semaphore?** Limit to N concurrent users of a resource.
78. **ThreadLocal?** Per-thread value; `remove()` in pools.
79. **Virtual threads?** JVM-managed lightweight threads (Java 21) for I/O-heavy work.
80. **Stop a thread?** `interrupt()` or a volatile flag; never `stop()`.

## Garbage collection
81. **When eligible?** Unreachable from GC roots.
82. **GC roots?** Stack locals, static fields, active threads, JNI refs.
83. **Generations?** Young (Eden, S0, S1) and Old.
84. **Minor GC?** Cleans young gen; fast.
85. **Default GC?** G1 (since Java 9).
86. **Low-pause GC?** ZGC, Shenandoah.
87. **System.gc()?** Only a request.
88. **Memory leak in Java?** Reachable but unused objects (static maps, caches).
89. **Weak vs soft reference?** Cleared next GC vs cleared when memory is low.
90. **Heap dump tool?** `jcmd GC.heap_dump`, analyse in Eclipse MAT.

## Java 8+
91. **Functional interface?** One abstract method.
92. **Lambda captures?** Effectively final locals.
93. **Stream lazy?** Runs only at a terminal operation.
94. **map vs flatMap?** One-to-one vs flatten nested.
95. **Stream reuse?** Not allowed.
96. **Optional orElse vs orElseGet?** Always evaluated vs only when empty.
97. **Default method purpose?** Evolve interfaces without breaking implementers.
98. **java.time vs Date?** Immutable, thread-safe, clearer.
99. **Type erasure?** Generic types removed after compilation.
100. **PECS?** Producer `extends`, consumer `super`.
