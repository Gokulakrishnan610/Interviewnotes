# 07 – Exception Handling

An **exception** is a problem while the program is running. If you handle it, the program can continue. If you don't, it stops.

```mermaid
flowchart TD
    T[Throwable] --> E[Error<br/>don't handle<br/>OutOfMemoryError<br/>StackOverflowError]
    T --> X[Exception]
    X --> C[Checked<br/>the compiler forces you<br/>IOException, SQLException]
    X --> R[RuntimeException = unchecked<br/>NullPointerException<br/>ArithmeticException<br/>ArrayIndexOutOfBoundsException]
```

| Checked | Unchecked |
|---|---|
| You must catch it or declare `throws` | No need to |
| Outside problems: file missing, database down | Usually mistakes in the code |

## 1. try, catch, finally

```java
public class TryCatch {
    static int test(String s) {
        try {
            int n = Integer.parseInt(s);
            return 100 / n;
        } catch (ArithmeticException e) {
            System.out.println("cannot divide by zero");
        } catch (NumberFormatException e) {
            System.out.println("not a number: " + s);
        } finally {
            System.out.println("finally always runs");     // even after a return
        }
        return -1;
    }

    public static void main(String[] args) {
        System.out.println(test("5"));
        System.out.println(test("0"));
        System.out.println(test("abc"));
    }
}
```

Output:

```text
finally always runs
20
cannot divide by zero
finally always runs
-1
not a number: abc
finally always runs
-1
```

Order matters: catch the **specific** exception first and the general `Exception` last, otherwise it doesn't compile.

`finally` is skipped only in rare cases, such as `System.exit()` or a JVM crash.

## 2. throw, throws and your own exception

| `throw` | `throws` |
|---|---|
| Creates the problem now | Warns that this method may cause it |
| Inside the method | In the method's first line |
| `throw new X("msg");` | `void pay() throws X` |

```java
class LowBalanceException extends Exception {           // extends Exception = checked
    LowBalanceException(String message) { super(message); }
}

public class CustomException {
    static double balance = 500;

    static void withdraw(double amount) throws LowBalanceException {
        if (amount > balance) {
            throw new LowBalanceException("Need " + (amount - balance) + " more");
        }
        balance -= amount;
    }

    public static void main(String[] args) {
        try {
            withdraw(200);
            System.out.println("left " + balance);
            withdraw(1000);
            System.out.println("this line never runs");
        } catch (LowBalanceException e) {
            System.out.println(e.getMessage());
        }
    }
}
```

Output:

```text
left 300.0
Need 700.0 more
```

## 3. try-with-resources
It closes files and connections **automatically**, so you don't need `finally`.

```java
class Resource implements AutoCloseable {
    Resource() { System.out.println("open"); }
    void use() { System.out.println("use"); }

    @Override
    public void close() { System.out.println("close"); }
}

public class AutoCloseDemo {
    public static void main(String[] args) {
        try (Resource r = new Resource()) {
            r.use();
        }
    }
}
```

Output:

```text
open
use
close
```

The DAO in your MVC project closes its connections in `finally`. This is the modern way to do the same thing.

## Interview questions
1. **final vs finally vs finalize?** `final` = cannot change. `finally` = a block that runs after try. `finalize()` = an old method called before garbage collection, now deprecated.
2. **Can there be a `try` without a `catch`?** Yes, with `finally` or with resources.
3. **Why avoid an empty catch block?** It hides the problem, so you never learn what failed.
4. **Exception vs Error?** You can recover from an exception. An error is usually serious and from the JVM.

## Try yourself
Write `setAge(int age)` that throws your own `InvalidAgeException` for an age below 0 or above 120.
