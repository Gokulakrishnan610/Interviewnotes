@file 04_stringbuffer.md
# 04 – StringBuffer: Every Method

`StringBuffer` has **exactly the same methods** as [StringBuilder](03_stringbuilder.md). The only difference: every method is `synchronized`, so one object can be shared safely by many threads, at the cost of speed. It is older (Java 1.0); `StringBuilder` came in Java 5 as the faster single-thread version.

```java
StringBuffer sbf = new StringBuffer("Hi");
sbf.append(" there").insert(0, ">> ").reverse();
```

## String vs StringBuilder vs StringBuffer

| | `String` | `StringBuilder` | `StringBuffer` |
|---|---|---|---|
| Mutable? | No | Yes | Yes |
| Thread-safe? | Yes (immutable) | No | Yes (synchronized methods) |
| Speed | Slow for repeated changes | Fastest | Slower than StringBuilder (locking) |
| Since | 1.0 | 5 | 1.0 |
| `equals` compares | contents | references | references |
| Use when | text does not change | building text in one thread (almost always) | building text shared between threads (rare) |

Every result below came from running the example on Java 23 with `StringBuffer`.

@include _builder_tables.inc StringBuilder=StringBuffer

## Thread-safety demo

```java
public class BufferThreads {
    public static void main(String[] args) throws InterruptedException {
        StringBuffer safe = new StringBuffer();
        StringBuilder unsafe = new StringBuilder();
        Runnable job = () -> {
            for (int i = 0; i < 10_000; i++) {
                safe.append('x');
                unsafe.append('x');
            }
        };
        Thread t1 = new Thread(job), t2 = new Thread(job);
        t1.start(); t2.start();
        t1.join(); t2.join();
        System.out.println("StringBuffer length  = " + safe.length());
        System.out.println("StringBuilder length = " + unsafe.length() + " (may be less, or the threads may even throw)");
    }
}
```

Typical output (the second number changes from run to run):

```plaintext
StringBuffer length  = 20000
StringBuilder length = 17342 (may be less, or the threads may even throw)
```

## Interview points
- Same API as StringBuilder; only the `synchronized` keyword differs.
- In real code prefer `StringBuilder`; text is almost never built by two threads at once.
- Neither overrides `equals`; both implement `Comparable` (Java 11), so `compareTo` compares contents.
- Both are `final` classes and extend `AbstractStringBuilder`.
