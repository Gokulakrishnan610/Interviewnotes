# 02 – Singleton Pattern

**Family:** Creational · **Practice:** [NeetCode – Singleton](https://neetcode.io/problems/singleton/question)

## Real-world scenarios (read this first)

> **In short:** use a Singleton when the whole application must share **exactly one** object of something, and creating a second one would waste resources or cause wrong results.

### Where you will use it
1. **Application config.** Settings are read once from `application.properties` at start-up. Every class asks `AppConfig.getInstance().get("db.url")`. Two config objects could hold different values: a bug.
2. **Logger.** All classes write to one log file. If each class opened its own `FileWriter`, lines would mix up and file handles would run out.
3. **Database connection pool.** Opening a DB connection is slow, so you keep a pool of, say, 10 open connections. There must be **one** pool; two pools would open 20 connections and hit the database's limit.
4. **Cache.** An in-memory cache of products or user sessions must be one shared map, or one class would miss what another class stored.
5. **Hardware or OS resources.** One printer spooler, one connection to a payment device in a shop, `Runtime.getRuntime()` for the JVM.
6. **ID generator.** An order-number counter must be one object, or two parts of the app would hand out the same number.

### Signs you need it
- Two copies of the object would be wrong (different data) or wasteful (double connections).
- Many unrelated classes need the same object and passing it everywhere is painful.

### Don't use it when
- You only want "easy global access" to something that could have many copies. It makes testing hard. In Spring projects, let the framework make it a single bean instead.

## 1. The problem
Some things must exist **only once** in the whole program:
- the app's settings (config),
- a logger that writes to one file,
- a database connection pool.

If any class can write `new Config()`, you may end up with two configs that disagree, or two pools that open twice the connections.

## 2. The idea
> **Singleton:** make sure a class has **only one object**, and give everyone **one global way** to get it.

**Real life:** a country has one president at a time. Everyone who says "the president" means the same person.

Three steps:
1. Make the constructor **private** so nobody outside can call `new`.
2. Keep the one object in a **private static** field.
3. Give a **public static** method `getInstance()` that returns it.

## 3. Class diagram

```mermaid
classDiagram
    class Logger {
        -Logger instance$
        -List~String~ lines
        -Logger()
        +getInstance()$ Logger
        +log(String msg)
        +count() int
    }
    Logger --> Logger : holds the only instance
```

`$` means static. `-Logger()` means the constructor is private.

## 4. The ways to write it

### a) Eager: create it when the class loads
```java
class EagerConfig {
    private static final EagerConfig INSTANCE = new EagerConfig();
    private EagerConfig() {}
    public static EagerConfig getInstance() { return INSTANCE; }
}
```
Simple and thread-safe (the JVM loads a class once). Downside: the object is created even if nobody uses it.

### b) Lazy: create it on first use (NOT thread-safe)
```java
class LazyConfig {
    private static LazyConfig instance;
    private LazyConfig() {}
    public static LazyConfig getInstance() {
        if (instance == null) instance = new LazyConfig();   // two threads can both see null!
        return instance;
    }
}
```

### c) Synchronized method: safe but slow
```java
public static synchronized LazyConfig getInstance() { ... }
```
Every call waits for a lock, even after the object exists.

### d) Double-checked locking: safe and fast
```java
class DbPool {
    private static volatile DbPool instance;      // volatile: other threads see the finished object
    private DbPool() {}
    public static DbPool getInstance() {
        if (instance == null) {                   // 1st check, no lock (fast path)
            synchronized (DbPool.class) {
                if (instance == null) {           // 2nd check, inside the lock
                    instance = new DbPool();
                }
            }
        }
        return instance;
    }
}
```

### e) Bill Pugh (static inner class): the one to remember
```java
class Settings {
    private Settings() {}
    private static class Holder {                 // loaded only when getInstance() is first called
        static final Settings INSTANCE = new Settings();
    }
    public static Settings getInstance() { return Holder.INSTANCE; }
}
```
Lazy **and** thread-safe, with no `synchronized`.

### f) Enum: the safest
```java
enum AppConfig {
    INSTANCE;
    String appName = "Notes";
}
// use: AppConfig.INSTANCE.appName
```
Safe against reflection and serialization (see question 3 below).

## 5. Complete program

```java
import java.util.ArrayList;
import java.util.List;

class Logger {
    private static Logger instance;
    private final List<String> lines = new ArrayList<>();

    private Logger() {
        System.out.println("Logger created");
    }

    public static synchronized Logger getInstance() {
        if (instance == null) instance = new Logger();
        return instance;
    }

    public void log(String msg) {
        lines.add(msg);
        System.out.println("[LOG " + lines.size() + "] " + msg);
    }

    public int count() { return lines.size(); }
}

class OrderService {
    void placeOrder() { Logger.getInstance().log("Order placed"); }
}

class PaymentService {
    void pay() { Logger.getInstance().log("Payment done"); }
}

public class SingletonDemo {
    public static void main(String[] args) {
        new OrderService().placeOrder();
        new PaymentService().pay();

        Logger a = Logger.getInstance();
        Logger b = Logger.getInstance();
        System.out.println("Same object? " + (a == b));
        System.out.println("Total logs: " + a.count());
    }
}
```

Output:

```text
Logger created
[LOG 1] Order placed
[LOG 2] Payment done
Same object? true
Total logs: 2
```

"Logger created" prints **once**, and both services wrote to the same list.

## 6. The race in the lazy version

```mermaid
sequenceDiagram
    participant T1 as Thread 1
    participant T2 as Thread 2
    participant C as LazyConfig
    T1->>C: instance == null? yes
    T2->>C: instance == null? yes
    T1->>C: new LazyConfig()  (object A)
    T2->>C: new LazyConfig()  (object B)
    Note over T1,T2: Two objects! The singleton is broken.
```

## 7. When to use it
- Exactly one shared thing: config, logger, cache, connection pool, a registry.

| Pros | Cons |
|---|---|
| One object, saved memory | Global state: hidden dependencies |
| One place to control access | Hard to unit test (you can't swap it for a fake easily) |
| Lazy creation is possible | Must handle threads carefully |

**In Java itself:** `Runtime.getRuntime()`, `Desktop.getDesktop()`.

## 8. Interview questions
1. **Why is the constructor private?** So no other class can call `new`.
2. **Why `volatile` in double-checked locking?** `new` is not one step (allocate, construct, assign). Without `volatile`, another thread may see the reference **before** the constructor finishes.
3. **How can a singleton be broken?**
   - **Reflection:** `constructor.setAccessible(true)` then `newInstance()`. Fix: throw an exception in the constructor if `instance != null`, or use an enum.
   - **Serialization:** reading the object back creates a new one. Fix: add `readResolve()` that returns `instance`, or use an enum.
   - **Cloning:** override `clone()` to throw an exception.
4. **Singleton vs a class with only static methods?** A singleton is an object: it can implement an interface, be passed as a parameter, and be created lazily. A static class can't.
5. **Is Spring's `@Component` a singleton?** Spring beans are singletons **per container** by default, not per JVM like this pattern.

## 9. Try yourself
1. Change `Logger` to the Bill Pugh version and check that the output is the same.
2. Start 5 threads that each call `LazyConfig.getInstance()` and print `hashCode()`. Run it several times. Do you ever see two different values? Now fix it.
3. Write a `Counter` singleton with `increment()` and `get()`. Use it from two classes.
