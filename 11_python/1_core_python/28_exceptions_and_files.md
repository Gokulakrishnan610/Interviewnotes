# 28 – Exceptions and Files

## try / except / else / finally

```mermaid
flowchart LR
    T[try block] -->|no error| E[else block] --> F[finally block<br/>always runs]
    T -->|error| X[matching except block] --> F
```

```python
def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("can't divide by zero")
        return None
    except TypeError as e:
        print("bad types:", e)
        return None
    else:
        print("no error")          # runs only if try had no exception
        return result
    finally:
        print("done")              # always runs, even after return

print(divide(10, 2))
print(divide(1, 0))
print(divide("a", 2))
```

Output:

```text
no error
done
5.0
can't divide by zero
done
None
bad types: unsupported operand type(s) for /: 'str' and 'int'
done
None
```

## Common exceptions

| Exception | When |
|---|---|
| `ValueError` | Right type, bad value: `int("abc")` |
| `TypeError` | Wrong type: `"a" + 1` |
| `IndexError` | List index out of range |
| `KeyError` | Missing dict key |
| `ZeroDivisionError` | Division by zero |
| `AttributeError` | Object has no such attribute or method |
| `NameError` | Variable not defined |
| `FileNotFoundError` | Opening a file that doesn't exist |
| `RecursionError` | Recursion too deep |
| `StopIteration` | `next()` on an exhausted iterator |
| `EOFError` | `input()` when there is no more input |

All of these inherit from `Exception`, which inherits from `BaseException`.

## Raising and custom exceptions

```python
class InsufficientBalance(Exception):
    def __init__(self, needed):
        super().__init__(f"need {needed} more")
        self.needed = needed

def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("amount must be positive")
    if amount > balance:
        raise InsufficientBalance(amount - balance)
    return balance - amount

for amt in [30, -5, 500]:
    try:
        print(withdraw(100, amt))
    except (ValueError, InsufficientBalance) as e:
        print(type(e).__name__, "-", e)
```

Output:

```text
70
ValueError - amount must be positive
InsufficientBalance - need 400 more
```

## EAFP vs LBYL
- **LBYL** (Look Before You Leap): `if key in d: x = d[key]`.
- **EAFP** (Easier to Ask Forgiveness than Permission): `try: x = d[key] except KeyError: ...`.

Python style prefers EAFP when failures are rare.

## Safe number input

```python
while True:
    try:
        n = int(input())
        break
    except ValueError:
        print("not a number, try again")
print("got", n)
```

Input:

```input
abc
12x
42
```

Output:

```text
not a number, try again
not a number, try again
got 42
```

## Files
Always open files with `with`: it **closes the file automatically**, even if an error happens.

| Mode | Meaning |
|---|---|
| `"r"` | Read (default); error if missing |
| `"w"` | Write; **erases** the file first |
| `"a"` | Append at the end |
| `"x"` | Create; error if it exists |
| `"rb"`, `"wb"` | Binary |

```python
import os
import tempfile

path = os.path.join(tempfile.mkdtemp(), "marks.txt")
with open(path, "w") as f:
    f.write("anu 95\n")
    f.write("ravi 82\n")
    f.writelines(["bala 77\n"])

with open(path, "a") as f:
    print("cid 60", file=f)            # print can write to a file

with open(path) as f:
    print(f.read().strip().split("\n"))

with open(path) as f:
    for line in f:                     # line by line: memory-friendly
        name, mark = line.split()
        if int(mark) > 80:
            print(name)

with open(path) as f:
    lines = f.readlines()
print(len(lines), repr(lines[0]))
```

Output:

```text
['anu 95', 'ravi 82', 'bala 77', 'cid 60']
anu
ravi
4 'anu 95\n'
```

`readlines()` keeps the `\n` at the end of each line, so use `line.strip()` or `split()`.

## CSV and JSON

```python
import csv
import io
import json

data = {"name": "GK", "skills": ["python", "java"], "cgpa": 8.5}
text = json.dumps(data)                 # dict → JSON string
print(text)
back = json.loads(text)                 # JSON string → dict
print(back["skills"][0])

buf = io.StringIO("name,marks\nanu,95\nravi,82\n")
for row in csv.DictReader(buf):
    print(row["name"], int(row["marks"]) + 1)
```

Output:

```text
{"name": "GK", "skills": ["python", "java"], "cgpa": 8.5}
python
anu 96
ravi 83
```

## Context managers
`with` works with any object that has `__enter__` and `__exit__`. You can write your own:

```python
import time
from contextlib import contextmanager

@contextmanager
def timer(label):
    start = time.perf_counter()
    yield                                  # the with-block runs here
    took = time.perf_counter() - start
    print(label, "finished", took >= 0)

with timer("loop"):
    total = sum(range(10000))
print(total)
```

Output:

```text
loop finished True
49995000
```
