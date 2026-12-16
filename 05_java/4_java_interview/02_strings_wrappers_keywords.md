# 02 – Strings, Wrappers and Keywords

## 1. The String pool

```mermaid
flowchart LR
    subgraph Heap
        subgraph Pool["String pool"]
            J["literal: java"]
        end
        N["String object: java<br/>(made by new)"]
    end
    a[a] --> J
    b[b] --> J
    c[c] --> N
```

```java
public class StringPoolDemo {
    public static void main(String[] args) {
        String a = "java";                 // goes into the pool
        String b = "java";                 // reuses the same pool object
        String c = new String("java");     // always a NEW object on the heap
        String d = c.intern();             // returns the pool copy

        System.out.println(a == b);        // same object
        System.out.println(a == c);        // different objects
        System.out.println(a.equals(c));   // same content
        System.out.println(a == d);

        String e = "ja" + "va";            // both literals: joined at COMPILE time
        String part = "ja";
        String f = part + "va";            // variable: joined at RUN time, new object
        System.out.println(a == e);
        System.out.println(a == f);
    }
}
```

Output:

```text
true
false
true
true
true
false
```

**How many objects does `new String("java")` create?** Up to **two**: one in the pool for the literal `"java"` (if it's not there already) and one normal heap object.

## 2. Why is String immutable?
1. **String pool:** many variables share one object. If one could change it, all would change.
2. **Security:** file paths, URLs, DB usernames are strings. They can't be changed after a check.
3. **Thread safety:** immutable objects can be shared between threads with no locks.
4. **HashMap keys:** the hash code is cached and never changes, so lookups stay correct and fast.

## 3. String vs StringBuilder vs StringBuffer

| | String | StringBuilder | StringBuffer |
|---|---|---|---|
| Changeable | No | Yes | Yes |
| Thread-safe | Yes (immutable) | No | Yes (`synchronized` methods) |
| Speed for many changes | Slow (new object each time) | **Fastest** | Slower than StringBuilder |
| Use when | Value doesn't change | Building strings in one thread (loops) | Rare today |

```java
String s = "";
for (int i = 0; i < 10000; i++) s += i;        // creates ~10,000 throw-away objects

StringBuilder sb = new StringBuilder();
for (int i = 0; i < 10000; i++) sb.append(i);   // one buffer that grows
```

## 4. Wrapper classes, autoboxing and the Integer cache

```java
public class WrapperDemo {
    public static void main(String[] args) {
        Integer a = 127, b = 127;
        Integer c = 128, d = 128;
        System.out.println(a == b);          // cached: -128 to 127
        System.out.println(c == d);          // outside the cache: two objects
        System.out.println(c.equals(d));     // always compare wrappers with equals

        Long big = 127L;
        System.out.println(big.equals(127)); // Long vs Integer: different types!

        Integer nothing = null;
        try {
            int x = nothing;                 // auto-unboxing null
        } catch (NullPointerException e) {
            System.out.println("NPE from unboxing null");
        }
    }
}
```

Output:

```text
true
false
true
false
NPE from unboxing null
```

- **Autoboxing:** `int` → `Integer` automatically (`list.add(5)`). **Unboxing:** `Integer` → `int`.
- `Integer.valueOf()` uses the cache; `new Integer()` is deprecated.
- Caches exist for `Byte`, `Short`, `Integer`, `Long` (−128..127), `Character` (0..127) and `Boolean`.

## 5. Keywords interviewers love

### `static`
Belongs to the **class**, not to an object. One copy shared by all objects.
- **static variable:** shared counter, constants.
- **static method:** called without an object; can't use `this` or instance fields directly.
- **static block:** runs **once** when the class is loaded.
- **static nested class:** doesn't need an outer object (used in the Builder pattern).

```java
class Student {
    static int count = 0;
    static { System.out.println("class loaded"); }
    Student() { count++; }
}

public class StaticDemo {
    public static void main(String[] args) {
        System.out.println("main starts");
        new Student();
        new Student();
        System.out.println("students: " + Student.count);
    }
}
```

Output:

```text
main starts
class loaded
students: 2
```

The static block ran only when `Student` was **first used**, not at program start.

### `final`, `finally`, `finalize`

| | Meaning |
|---|---|
| `final` variable | Can be assigned only once (a constant). For an object, the **reference** can't change; the object's fields still can |
| `final` method | Can't be overridden |
| `final` class | Can't be extended (`String`, `Integer`) |
| `finally` | Block that runs after `try`/`catch` whether or not an exception happened |
| `finalize()` | Old method the GC might call before removing an object. **Deprecated since Java 9**, don't use it |

```java
final List<String> names = new ArrayList<>();
names.add("Gokul");          // OK: the list's contents can change
// names = new ArrayList<>(); // compile error: the reference is final
```

### Other keywords
| Keyword | One-line answer |
|---|---|
| `this` | The current object. `this(...)` calls another constructor of the same class |
| `super` | The parent part of the object. `super(...)` calls the parent constructor (must be first line) |
| `transient` | Field is **skipped** during serialization (passwords, caches) |
| `volatile` | Every read/write goes to main memory, so all threads see the latest value (file 07) |
| `synchronized` | Only one thread at a time may run the block/method for that lock (file 06) |
| `instanceof` | Checks the object's type. Java 16+: `if (o instanceof String s) s.length();` |
| `native` | Method written in C/C++ (via JNI) |
| `strictfp` | Old: forced strict floating point. Has no effect since Java 17 |
| `var` | (Java 10+) Local variable type is inferred: `var list = new ArrayList<String>();` |

## 6. Interview questions
1. **`equals()` vs `==` for strings?** `==` checks if both refer to the same object. `equals()` checks the characters. Always use `equals()` (or `equalsIgnoreCase()`).
2. **What does `intern()` do?** Returns the pool copy of the string, adding it to the pool if needed.
3. **Is `StringBuilder` thread-safe?** No. Use it as a local variable in one thread.
4. **Can a static method use `this`?** No. There is no object.
5. **Can we override a static method?** No. A child's static method with the same signature **hides** it; which one runs depends on the reference type, not the object.
6. **Why is `char[]` preferred over `String` for passwords?** A `String` stays in memory (maybe in the pool) until GC; a `char[]` can be wiped with zeros right after use.
7. **Can a `final` variable be left without a value?** Yes, a "blank final", but it must be assigned in **every** constructor (or a static block for `static final`).
8. **What is the default value of a local variable?** None. Locals must be assigned before use (fields get defaults: `0`, `false`, `null`).
9. **`String.valueOf(null)` vs `obj.toString()` on null?** `String.valueOf((Object) null)` returns `"null"`; `null.toString()` throws `NullPointerException`.
10. **How do you reverse a String?** `new StringBuilder(s).reverse().toString()`.
