# 01 – Introduction to Java

## 1. What is Java?
Java is an **object-oriented**, **platform-independent** programming language. You write the code once, and it runs on Windows, Mac or Linux without changes.

## 2. How a Java program runs

```mermaid
flowchart LR
    A[Hello.java<br/>source code] -- javac --> B[Hello.class<br/>bytecode]
    B --> C[JVM on Windows]
    B --> D[JVM on Mac]
    B --> E[JVM on Linux]
```

- `javac` (the compiler) turns your code into **bytecode**, not into machine code.
- The **JVM** on each system turns bytecode into machine code for that system.
- So the *bytecode* is platform-independent, but the *JVM* is platform-dependent.

## 3. JDK vs JRE vs JVM (asked very often)

```
JDK  =  JRE + development tools (javac, jar, debugger)
JRE  =  JVM + library classes (String, ArrayList, ...)
JVM  =  runs the bytecode
```

| You want to | You need |
|---|---|
| Write and compile Java | JDK |
| Only run a Java program | JRE |

## 4. First program

```java
public class Hello {
    public static void main(String[] args) {
        System.out.println("Hello, Java!");
    }
}
```

Output:

```text
Hello, Java!
```

Save it as `Hello.java`, because a **public class name must match the file name**. Then:

```bash
javac Hello.java
java Hello
```

### Every word in `public static void main(String[] args)`

| Word | Meaning |
|---|---|
| `public` | The JVM can call it from outside the class |
| `static` | The JVM can call it without creating an object |
| `void` | It returns nothing |
| `main` | The name the JVM looks for |
| `String[] args` | Values passed from the command line |

## 5. Printing

```java
public class PrintDemo {
    public static void main(String[] args) {
        System.out.print("A");            // stays on the same line
        System.out.print("B");
        System.out.println("C");          // goes to the next line
        System.out.println("Sum = " + 5 + 3);     // left to right: text first
        System.out.println("Sum = " + (5 + 3));   // brackets first
        System.out.println("Tab\there, quote: \"hi\"");
        System.out.printf("%d %.2f %s%n", 10, 3.14159, "ok");
    }
}
```

Output:

```text
ABC
Sum = 53
Sum = 8
Tab	here, quote: "hi"
10 3.14 ok
```

`"Sum = " + 5 + 3` prints `53`. Once a String is on the left, `+` joins instead of adding.

## 6. Comments and naming

```java
// single line comment
/* multi-line
   comment */
```

| Thing | Style | Example |
|---|---|---|
| Class | PascalCase | `StudentMarks` |
| Variable, method | camelCase | `totalMarks`, `getName()` |
| Constant | UPPER_CASE | `MAX_SIZE` |

## Solved problem: print a name card

**Problem:** print a name and age inside a box.

```java
public class NameCard {
    public static void main(String[] args) {
        String name = "Arun";
        int age = 21;
        System.out.println("+----------------+");
        System.out.printf("| Name : %-7s |%n", name);   // %-7s = 7 spaces wide, left aligned
        System.out.printf("| Age  : %-7d |%n", age);
        System.out.println("+----------------+");
    }
}
```

Output:

```text
+----------------+
| Name : Arun    |
| Age  : 21      |
+----------------+
```

## Interview questions
1. **Why is Java platform-independent?** It compiles to bytecode, which any system's JVM can run.
2. **Is the JVM platform-independent?** No. Each operating system has its own JVM.
3. **Why is `main` static?** So the JVM can call it without creating an object.
4. **Is Java purely object-oriented?** No, because primitives such as `int` are not objects.
5. **What is JIT?** The Just-In-Time compiler inside the JVM. It converts frequently used bytecode into machine code so it runs faster.
