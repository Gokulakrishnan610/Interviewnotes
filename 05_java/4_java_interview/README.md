# Java Interview Questions (Part 4)

Parts 1–3 taught Java. This part is what interviewers **ask** about Java: how it works inside, the tricky cases, threads, memory and garbage collection, and scenario questions ("your app is slow, what do you check?").

```mermaid
flowchart LR
    A[JVM and memory] --> B[Strings, keywords, OOP traps]
    B --> C[Collections internals]
    C --> D[Exceptions]
    D --> E[Threads and concurrency]
    E --> F[Garbage collection]
    F --> G[Java 8 and modern Java]
    G --> H[Output questions and scenarios]
```

| # | File | Most asked questions in it |
|---|---|---|
| 01 | [JVM, JDK, JRE and memory](01_jvm_and_memory.md) | How a program runs, class loaders, JIT, stack vs heap, metaspace |
| 02 | [Strings, wrappers and keywords](02_strings_wrappers_keywords.md) | String pool, `==` vs `equals`, Integer cache, `static`, `final`, `transient` |
| 03 | [OOP tricky questions](03_oop_tricky_questions.md) | Overriding rules, static hiding, interfaces in Java 8+, immutable class, `equals`/`hashCode` |
| 04 | [Collections internals](04_collections_internals.md) | How `HashMap` works, resize, treeify, `ConcurrentHashMap`, fail-fast, LRU cache |
| 05 | [Exceptions](05_exceptions.md) | Hierarchy, checked vs unchecked, `finally` traps, try-with-resources |
| 06 | [Multithreading basics](06_multithreading_basics.md) | Thread lifecycle, `start` vs `run`, `synchronized`, `wait`/`notify`, producer–consumer |
| 07 | [Concurrency (advanced)](07_concurrency_advanced.md) | `volatile`, atomics, locks, deadlock, thread pools, `CompletableFuture`, virtual threads |
| 08 | [Garbage collection and memory](08_garbage_collection.md) | Generations, GC roots, G1/ZGC, memory leaks, OutOfMemoryError, reference types |
| 09 | [Java 8 and modern Java](09_java8_and_modern_java.md) | Lambdas, streams, `Optional`, records, `var`, switch expressions |
| 10 | [Generics, serialization, reflection](10_generics_serialization_reflection.md) | Type erasure, wildcards (PECS), `serialVersionUID`, annotations |
| 11 | [Guess the output](11_guess_the_output.md) | 25 tricky snippets with answers |
| 12 | [Scenario questions](12_scenario_questions.md) | "Production is slow", "two threads, one counter", "1 crore rows", design choices |
| 13 | [Rapid-fire revision](13_rapid_fire.md) | 100 one-line answers for the night before |

## How to answer a Java theory question
1. **One-line definition.** "The String pool is a special area in the heap where Java keeps one copy of each string literal."
2. **Why it exists.** "To save memory, because the same literals repeat a lot."
3. **A tiny example**, written or said: `"a" == "a"` is `true`, `new String("a") == "a"` is `false`.
4. **A trap or edge case** — this is what makes you stand out: "That's also why we compare strings with `equals()`."

Every program in this part was compiled and run on Java 23. Where the output can change between runs (threads), the note says so.
