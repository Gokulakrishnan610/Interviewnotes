# 05 – Exceptions

## 1. The hierarchy

```mermaid
flowchart TB
    T[Throwable] --> E[Error<br/>JVM problems: don't catch]
    T --> X[Exception]
    E --> E1[OutOfMemoryError]
    E --> E2[StackOverflowError]
    X --> C["Checked exceptions<br/>(compiler forces you to handle)"]
    X --> R["RuntimeException<br/>(unchecked)"]
    C --> C1[IOException]
    C --> C2[SQLException]
    C --> C3[InterruptedException]
    R --> R1[NullPointerException]
    R --> R2[ArrayIndexOutOfBoundsException]
    R --> R3[ArithmeticException]
    R --> R4[IllegalArgumentException]
    R --> R5[ClassCastException]
```

| | Checked | Unchecked |
|---|---|---|
| Extends | `Exception` (not `RuntimeException`) | `RuntimeException` or `Error` |
| Compiler | Forces `try-catch` or `throws` | Doesn't care |
| Meaning | Expected problems **outside** your control (file missing, network down) | **Bugs** in code (null, bad index) |
| Examples | `IOException`, `SQLException` | `NullPointerException`, `IllegalStateException` |

## 2. `finally` traps (output questions)

```java
public class FinallyTraps {
    static int test1() {
        try {
            return 1;
        } finally {
            System.out.println("finally runs even after return");
        }
    }

    static int test2() {
        try {
            return 1;
        } finally {
            return 2;                    // overrides the try's return (bad practice)
        }
    }

    static int test3() {
        int x = 10;
        try {
            return x;                    // the VALUE 10 is saved now
        } finally {
            x = 20;                      // changing x doesn't change what's returned
        }
    }

    public static void main(String[] args) {
        System.out.println(test1());
        System.out.println(test2());
        System.out.println(test3());
    }
}
```

Output:

```text
finally runs even after return
1
2
10
```

**When does `finally` NOT run?** `System.exit()`, the JVM crashes, the thread is killed, or an infinite loop/deadlock inside `try`.

## 3. try-with-resources (Java 7)
Any object that implements `AutoCloseable` is closed automatically, in **reverse** order, even if an exception happens.

```java
class Resource implements AutoCloseable {
    private final String name;
    Resource(String name) { this.name = name; System.out.println("open " + name); }
    @Override public void close() { System.out.println("close " + name); }
}

public class TryWithResources {
    public static void main(String[] args) {
        try (Resource db = new Resource("db"); Resource file = new Resource("file")) {
            System.out.println("working");
            throw new IllegalStateException("boom");
        } catch (IllegalStateException e) {
            System.out.println("caught " + e.getMessage());
        }
    }
}
```

Output:

```text
open db
open file
working
close file
close db
caught boom
```

If `close()` also throws, that exception is attached as a **suppressed** exception (`e.getSuppressed()`) instead of hiding the main one.

## 4. Custom exceptions

```java
class InsufficientBalanceException extends Exception {          // checked
    InsufficientBalanceException(String msg) { super(msg); }
}

class Account {
    private double balance = 1000;
    void withdraw(double amount) throws InsufficientBalanceException {
        if (amount <= 0) throw new IllegalArgumentException("Amount must be positive");  // unchecked: a bug
        if (amount > balance) throw new InsufficientBalanceException("Balance is only " + balance);
        balance -= amount;
        System.out.println("Withdrew " + amount + ", left " + balance);
    }
}

public class CustomExceptionDemo {
    public static void main(String[] args) {
        Account acc = new Account();
        double[] tries = {300, 5000, -1};
        for (double t : tries) {
            try {
                acc.withdraw(t);
            } catch (InsufficientBalanceException e) {
                System.out.println("Business error: " + e.getMessage());
            } catch (IllegalArgumentException e) {
                System.out.println("Bad input: " + e.getMessage());
            }
        }
    }
}
```

Output:

```text
Withdrew 300.0, left 700.0
Business error: Balance is only 700.0
Bad input: Amount must be positive
```

**Checked or unchecked for a custom exception?** Checked if the caller can reasonably **recover** (show "low balance" to the user). Unchecked for programming errors. Many modern frameworks (Spring) prefer unchecked to avoid `throws` everywhere.

## 5. Rules people get wrong
- **Catch order:** child before parent. `catch (Exception e)` before `catch (IOException e)` is a **compile error** (unreachable code).
- **Multi-catch:** `catch (IOException | SQLException e)` — the types must not be parent and child.
- **Overriding and `throws`:** the child method can throw the same, narrower or **no** checked exceptions, never new or broader ones. Unchecked: anything.
- **`throw` vs `throws`:** `throw new X()` throws one now (inside a method). `throws X` in the signature warns callers.
- **Swallowing exceptions** (`catch (Exception e) {}`) hides bugs. At least log it.
- **Exception chaining:** `throw new ServiceException("Order failed", e);` keeps the original cause.

## 6. Interview questions
1. **Error vs Exception?** `Error` is a serious JVM problem you normally can't recover from (`OutOfMemoryError`). `Exception` is something the program can handle.
2. **Can we catch `Error`?** Technically yes (`catch (StackOverflowError e)`), but you shouldn't, except to log and exit.
3. **Can we have `try` without `catch`?** Yes, `try-finally` or try-with-resources.
4. **Is `finally` executed if there is a `return` in `catch`?** Yes.
5. **What is `NullPointerException`'s helpful message?** Since Java 14, the message names the null part: `Cannot invoke "String.length()" because "name" is null`.
6. **`ClassCastException` example?** `Object o = "hi"; Integer i = (Integer) o;`
7. **Why is catching `Exception` everywhere bad?** It also catches bugs (`NullPointerException`) you should fix, and hides the real type.
8. **What is `InterruptedException` for?** Another thread asked this one to stop while it was sleeping or waiting. Restore the flag with `Thread.currentThread().interrupt()` if you can't handle it.
9. **What happens if an exception is thrown in a static block?** The class fails to load: `ExceptionInInitializerError`, and later uses give `NoClassDefFoundError`.
10. **Checked exceptions and lambdas?** Standard functional interfaces (`Function`, `Consumer`) don't declare checked exceptions, so you must catch inside the lambda or wrap it in an unchecked one.
