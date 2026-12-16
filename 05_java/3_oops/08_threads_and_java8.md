# 08 – Threads, Java 8 and Generics (basics)

## Part A: Threads
A **thread** is a separate path of work inside a program. Several threads can run at the same time.

```mermaid
flowchart LR
    N[New] -- start --> R[Runnable]
    R --> W[Blocked / Waiting]
    W --> R
    R --> T[Terminated]
```

### Two ways to create one

```java
class MyThread extends Thread {
    @Override
    public void run() { System.out.println("thread class"); }
}

public class ThreadDemo {
    public static void main(String[] args) throws InterruptedException {
        MyThread a = new MyThread();
        a.start();
        a.join();                        // wait until a finishes

        Runnable task = () -> System.out.println("runnable");
        Thread b = new Thread(task);
        b.start();
        b.join();
        System.out.println("main ends");
    }
}
```

Output:

```text
thread class
runnable
main ends
```

`Runnable` is preferred, because your class can still extend another class.

**`start()` vs `run()`:** `start()` creates a new thread. Calling `run()` directly is just a normal method call in the current thread.

### Race condition and `synchronized`
`count++` is really three steps: read, add, write. Two threads can read the same old value, so one update is lost. `synchronized` lets in only one thread at a time.

```java
public class SyncDemo {
    static int count = 0;

    static synchronized void increase() { count++; }

    public static void main(String[] args) throws InterruptedException {
        Runnable task = () -> {
            for (int i = 0; i < 10000; i++) increase();
        };
        Thread a = new Thread(task), b = new Thread(task);
        a.start();
        b.start();
        a.join();
        b.join();
        System.out.println(count);      // without synchronized it could be less than 20000
    }
}
```

Output:

```text
20000
```

| `sleep()` | `wait()` |
|---|---|
| In `Thread` | In `Object` |
| Keeps the lock | Releases the lock |
| Wakes after the time | Wakes on `notify()`, or after a time limit if you gave one |

## Part B: Java 8

### Lambda and streams
A **stream** processes a collection step by step: filter → change → collect.

```java
import java.util.Arrays;
import java.util.List;
import java.util.stream.Collectors;

public class StreamDemo {
    public static void main(String[] args) {
        List<Integer> nums = Arrays.asList(5, 2, 8, 3, 8, 4);
        List<Integer> result = nums.stream()
                .filter(n -> n % 2 == 0)       // keep the even ones
                .distinct()                    // remove duplicates
                .map(n -> n * n)               // change each one
                .sorted()
                .collect(Collectors.toList());
        System.out.println(result);

        int sum = nums.stream().mapToInt(n -> n).sum();
        System.out.println(sum);

        List<String> names = Arrays.asList("Arun", "Priya", "Anu");
        System.out.println(names.stream().collect(Collectors.groupingBy(s -> s.charAt(0))));
    }
}
```

Output:

```text
[4, 16, 64]
30
{P=[Priya], A=[Arun, Anu]}
```

### Optional
A box that may or may not hold a value. It helps you avoid `NullPointerException`.

```java
import java.util.Optional;

public class OptionalDemo {
    static Optional<String> find(int id) {
        return id == 1 ? Optional.of("Arun") : Optional.empty();
    }

    public static void main(String[] args) {
        System.out.println(find(1).orElse("not found") + ", " + find(2).orElse("not found"));
    }
}
```

Output:

```text
Arun, not found
```

## Part C: Generics
`T` stands for "a type you choose later". One class works for every type, and mistakes are caught at compile time.

```java
class Box<T> {
    private T item;
    void set(T item) { this.item = item; }
    T get() { return item; }
}

public class GenericsDemo {
    public static void main(String[] args) {
        Box<String> a = new Box<>();
        a.set("hello");
        // a.set(5);              // compile error: only String is allowed
        Box<Integer> b = new Box<>();
        b.set(10);
        System.out.println(a.get().length() + " " + (b.get() + 5));
    }
}
```

Output:

```text
5 15
```

## Try yourself
1. From a list of names, use a stream to get those longer than 4 letters, in uppercase.
2. Write a generic method that prints any array.
