# 01 – JVM, JDK, JRE and Memory

## 1. JDK vs JRE vs JVM

```mermaid
flowchart TB
    subgraph JDK["JDK (Java Development Kit)"]
        T["Tools: javac, jar, javadoc, jdb, jshell"]
        subgraph JRE["JRE (Java Runtime Environment)"]
            L["Class libraries: java.lang, java.util, ..."]
            subgraph JVM["JVM (Java Virtual Machine)"]
                X["Class loader, memory areas, execution engine, GC"]
            end
        end
    end
```

| | What it is | Who needs it |
|---|---|---|
| **JVM** | The program that runs bytecode (`.class` files) | Every machine that runs Java |
| **JRE** | JVM + standard libraries | Users who only run Java apps |
| **JDK** | JRE + compiler (`javac`) and tools | Developers |

Since Java 11, Oracle no longer ships a separate JRE download; you install a JDK (or build a small runtime with `jlink`).

**Is the JVM platform independent?** No. Java **bytecode** is platform independent; each OS has its **own JVM** that understands the same bytecode. "Write once, run anywhere."

## 2. What happens when you run a Java program

```mermaid
flowchart LR
    A[Hello.java] -->|javac| B[Hello.class<br/>bytecode]
    B -->|java Hello| C[Class loader]
    C --> D[Bytecode verifier]
    D --> E[Interpreter runs it]
    E -->|"code runs often (hot)"| F[JIT compiler<br/>turns it into machine code]
```

1. `javac` compiles source to **bytecode**.
2. The **class loader** loads `.class` files into memory, only when a class is first used (lazy).
3. The **verifier** checks the bytecode is safe (no illegal memory access, correct types).
4. The **interpreter** starts running it line by line.
5. The **JIT (Just-In-Time) compiler** notices "hot" methods that run many times and compiles them to native machine code, so they run much faster. This is why Java warms up: the first requests are slower.

### Class loaders (asked often)

| Loader | Loads |
|---|---|
| **Bootstrap** | Core classes (`java.lang.String`, `java.util.*`). Written in native code |
| **Platform** (was Extension) | Other JDK modules (`java.sql`, ...) |
| **Application** (System) | Your classes from the classpath |

**Delegation model:** a loader first asks its **parent**. Only if the parent can't find the class does it load it itself. So nobody can sneak in a fake `java.lang.String`.

**Class loading steps:** Loading → Linking (verify, prepare static fields with default values, resolve) → Initialization (run `static` blocks and static field values).

## 3. JVM memory areas

```mermaid
flowchart TB
    subgraph Shared["Shared by all threads"]
        H["Heap: all objects and arrays<br/>(young + old generation)"]
        M["Metaspace: class info, method code,<br/>static variables' class data"]
    end
    subgraph PerThread["One per thread"]
        S["Stack: one frame per method call<br/>(local variables, references, partial results)"]
        P["PC register: which instruction is next"]
        N["Native method stack"]
    end
```

| Area | Stores | Shared? | Error when full |
|---|---|---|---|
| **Heap** | Objects, arrays, the String pool (since Java 7) | Yes | `OutOfMemoryError: Java heap space` |
| **Stack** | Method frames: local primitives, references to objects | No, one per thread | `StackOverflowError` |
| **Metaspace** (Java 8+, replaced PermGen) | Class metadata | Yes | `OutOfMemoryError: Metaspace` |
| **PC register** | Address of the current instruction | No | — |

```java
public class MemoryDemo {
    static int counter = 0;                    // the variable lives with the class

    public static void main(String[] args) {
        int age = 21;                          // stack: the value 21
        String name = "Gokul";                 // stack: a reference; the String is in the pool (heap)
        int[] marks = new int[3];              // stack: a reference; the array is on the heap
        counter++;
        System.out.println(name + " " + age + " " + marks.length + " " + counter);
    }
}
```

Output:

```text
Gokul 21 3 1
```

### StackOverflowError: recursion without a base case

```java
public class OverflowDemo {
    static int depth = 0;

    static void dive() {
        depth++;
        dive();                     // no base case: a new frame every call
    }

    public static void main(String[] args) {
        try {
            dive();
        } catch (StackOverflowError e) {
            System.out.println("StackOverflowError caught, depth > 1000: " + (depth > 1000));
        }
    }
}
```

Output:

```text
StackOverflowError caught, depth > 1000: true
```

The exact depth depends on the stack size (`-Xss`), so we only print whether it went deep.

## 4. Is Java pass by value or pass by reference?
**Always pass by value.** For objects, the value that is copied is the **reference** (the address). So:
- changing the object's **fields** through the copy is visible outside,
- making the copy point to a **new** object is not.

```java
class Box { int value; }

public class PassByValue {
    static void change(Box b) { b.value = 99; }        // same object: visible
    static void replace(Box b) { b = new Box(); b.value = 5; }  // new object: not visible

    public static void main(String[] args) {
        Box box = new Box();
        change(box);
        System.out.println(box.value);
        replace(box);
        System.out.println(box.value);
    }
}
```

Output:

```text
99
99
```

## 5. Interview questions
1. **Why is Java not 100% object-oriented?** Because of the 8 primitive types (`int`, `char`, ...), which are not objects.
2. **Why is `main` `public static void`?** `public`: the JVM must call it from outside. `static`: no object exists yet. `void`: it returns nothing to the JVM (use `System.exit(code)` for an exit code).
3. **Can we overload `main`?** Yes, but the JVM only calls `main(String[] args)`.
4. **What is the JIT compiler?** Part of the JVM that compiles frequently used bytecode into native code at run time to speed it up.
5. **What is bytecode?** The instruction set of the JVM, stored in `.class` files. Same on every OS.
6. **PermGen vs Metaspace?** PermGen (before Java 8) was a fixed-size part of the heap for class data, so it often ran out. Metaspace (Java 8+) is in **native memory** and grows by default.
7. **Where is the String pool?** In the heap since Java 7 (it was in PermGen before).
8. **What is a ClassNotFoundException vs NoClassDefFoundError?** `ClassNotFoundException`: checked, thrown when you load a class **by name** at run time (`Class.forName("x")`) and it's missing. `NoClassDefFoundError`: an error when a class that **was present at compile time** is missing at run time.
9. **Can two threads share local variables?** No. Locals live on each thread's own stack. Objects on the heap can be shared, which is why thread safety matters.
10. **What do `-Xms`, `-Xmx`, `-Xss` mean?** Starting heap size, maximum heap size, stack size per thread. Example: `java -Xms512m -Xmx2g App`.
