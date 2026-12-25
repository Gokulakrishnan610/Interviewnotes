# 08 – Exception Handling

An **exception** is a problem while the program is running. If you handle it, the program can continue. If you don't, it stops.

Exceptions are **classes** too, which is why this topic belongs to OOP:

```mermaid
flowchart TD
    B[BaseException] --> K[KeyboardInterrupt<br/>SystemExit<br/>don't catch these]
    B --> E[Exception]
    E --> V[ValueError<br/>int of abc]
    E --> T[TypeError<br/>5 + a string]
    E --> A[ArithmeticError] --> Z[ZeroDivisionError]
    E --> L[LookupError] --> I[IndexError]
    L --> KE[KeyError]
    E --> AT[AttributeError<br/>a.nothing]
    E --> O[OSError] --> F[FileNotFoundError]
```

## 1. try, except, else, finally

| Block | Runs |
|---|---|
| `try` | Always: the code that may fail |
| `except` | Only if there was an error |
| `else` | Only if there was **no** error (Java doesn't have this) |
| `finally` | Always, even after a `return` |

```python
def test(text):
    try:
        n = int(text)
        answer = 100 // n
    except ZeroDivisionError:
        print("cannot divide by zero")
    except ValueError:
        print("not a number:", text)
    else:
        print("answer", answer)
    finally:
        print("finally always runs")

test("5")
test("0")
test("abc")
```

Output:

```text
answer 20
finally always runs
cannot divide by zero
finally always runs
not a number: abc
finally always runs
```

**Order matters:** write the specific exception first and the general `Exception` last. The first match wins.

### More useful forms

```python
try:
    numbers = [1, 2, 3]
    print(numbers[10])
except (IndexError, KeyError) as e:       # two types, and keep the error in e
    print(type(e).__name__, "-", e)
```

Output:

```text
IndexError - list index out of range
```

Avoid a bare `except:`. It hides every mistake, even Ctrl+C.

## 2. `raise`: creating an error yourself

`raise` is Java's `throw`. Use it when the caller gave you bad data.

```python
class Student:
    def __init__(self, name, marks):
        if marks < 0 or marks > 100:
            raise ValueError("marks must be 0 to 100")
        self.name = name
        self.marks = marks

try:
    a = Student("Arun", 150)
    print("this line never runs")
except ValueError as e:
    print("Error:", e)
```

Output:

```text
Error: marks must be 0 to 100
```

## 3. Your own exception

Inherit from `Exception`. Often `pass` is enough.

```python
class LowBalanceError(Exception):
    pass

class Account:
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        if amount > self.balance:
            raise LowBalanceError(f"Need {amount - self.balance} more")
        self.balance -= amount

a = Account(500)
try:
    a.withdraw(200)
    print("left", a.balance)
    a.withdraw(1000)
    print("this line never runs")
except LowBalanceError as e:
    print(e)
```

Output:

```text
left 300
Need 700 more
```

**Why not just use `ValueError`?** The name tells the reader what happened, and the caller can catch only this problem.

## 4. `with`: closing things automatically

It is Java's try-with-resources. `with` calls `__enter__` at the start and `__exit__` at the end, even if there is an error.

```python
class Resource:
    def __enter__(self):
        print("open")
        return self

    def use(self):
        print("use")

    def __exit__(self, error_type, error, traceback):
        print("close")

with Resource() as r:
    r.use()
```

Output:

```text
open
use
close
```

The most common use is a file: `with open("data.txt") as f:`. The file is closed for you.

## Java vs Python

| | Java | Python |
|---|---|---|
| Keywords | `try / catch / finally` | `try / except / else / finally` |
| Create an error | `throw new X("msg")` | `raise X("msg")` |
| Warn the caller | `throws X` | Nothing (write it in the docs) |
| Checked exceptions | Yes, the compiler forces you | **No**, all are unchecked |
| Two types together | `catch (A \| B e)` | `except (A, B) as e` |
| Auto close | `try (Resource r = ...)` | `with Resource() as r` |
| Own exception | `extends Exception` | `class MyError(Exception)` |
| Usual style | Check first with `if` | Try it, and handle the error |

## Solved problem: ticket booking

```python
class NoSeatsError(Exception):
    pass

class Bus:
    def __init__(self, seats):
        self.seats = seats

    def book(self, count):
        if count <= 0:
            raise ValueError("count must be positive")
        if count > self.seats:
            raise NoSeatsError(f"only {self.seats} left")
        self.seats -= count
        return self.seats

bus = Bus(5)
for count in [2, -1, 10, 3]:
    try:
        left = bus.book(count)
        print("booked", count, "- left", left)
    except NoSeatsError as e:
        print("no seats:", e)
    except ValueError as e:
        print("bad input:", e)
```

Output:

```text
booked 2 - left 3
bad input: count must be positive
no seats: only 3 left
booked 3 - left 0
```

## Interview questions
1. **`except` vs `finally`?** `except` runs only on an error. `finally` always runs.
2. **What is `else` in try?** It runs when there was no error.
3. **`raise` vs Java's `throw`?** The same idea.
4. **Does Python have checked exceptions?** No.
5. **How do you create your own exception?** `class MyError(Exception): pass`.
6. **Why avoid a bare `except:`?** It catches everything, even Ctrl+C, and hides real mistakes.
7. **What happens if both `try` and `finally` have `return`?** The one in `finally` wins. Don't do this.
8. **What is a context manager?** An object with `__enter__` and `__exit__`, used by `with`.

## Try yourself
Write a `Person` class whose `set_age(age)` raises your own `InvalidAgeError` for an age below 0 or above 120.
