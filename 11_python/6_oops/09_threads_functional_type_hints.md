# 09 – Threads, Lambda Style and Type Hints (basics)

This page matches the Java page "Threads, Java 8 and Generics".

## Part A: Threads
A **thread** is a separate path of work inside a program.

### Two ways to create one

```python
import threading

def task():
    print("function in a thread")

class MyThread(threading.Thread):       # the OOP way
    def run(self):                      # override run()
        print("thread class")

a = MyThread()
a.start()
a.join()                                # wait until a finishes

b = threading.Thread(target=task)       # the simple way
b.start()
b.join()
print("main ends")
```

Output:

```text
thread class
function in a thread
main ends
```

**`start()` vs `run()`:** `start()` creates a new thread. Calling `run()` directly is a normal method call in the current thread. This is the same as Java.

### Race condition and `Lock`
`count += 1` is really three steps: read, add, write. Two threads can read the same old value, so one update is lost. A **lock** lets in only one thread at a time. It is Java's `synchronized`.

```python
import threading

class Counter:
    def __init__(self):
        self.count = 0
        self.lock = threading.Lock()

    def increase(self):
        with self.lock:                 # one thread at a time
            self.count += 1

def work(counter):
    for i in range(10000):
        counter.increase()

c = Counter()
a = threading.Thread(target=work, args=(c,))
b = threading.Thread(target=work, args=(c,))
a.start()
b.start()
a.join()
b.join()
print(c.count)
```

Output:

```text
20000
```

### The GIL: the big difference from Java
Normal Python has a **GIL (Global Interpreter Lock)**: only **one thread runs Python code at a time**.

| Work | Example | Use |
|---|---|---|
| Mostly **waiting** (I/O) | Downloads, files, database | `threading`: helps, because others run while one waits |
| Mostly **calculating** (CPU) | Big loops, image processing | `multiprocessing`: separate processes, each with its own GIL |

Newer versions also have an optional build without the GIL. The normal one still has it.

## Part B: Lambda, filter, map

Java has streams. Python has **comprehensions**, which are shorter.

```python
nums = [5, 2, 8, 3, 8, 4]

result = []                                  # the normal way
for n in nums:
    if n % 2 == 0:
        result.append(n * n)
print(result)

print([n * n for n in nums if n % 2 == 0])   # the same as a comprehension
print(sorted({n * n for n in nums if n % 2 == 0}))      # a set removes duplicates
print(list(map(lambda n: n * n, nums)))      # lambda = a small function without a name
print(sum(nums))
```

Output:

```text
[4, 64, 64, 16]
[4, 64, 64, 16]
[4, 16, 64]
[25, 4, 64, 9, 64, 16]
30
```

### Grouping objects

```python
class Student:
    def __init__(self, name, dept):
        self.name = name
        self.dept = dept

students = [Student("Arun", "CSE"), Student("Priya", "ECE"), Student("Anu", "CSE")]
groups = {}
for s in students:
    if s.dept not in groups:
        groups[s.dept] = []
    groups[s.dept].append(s.name)
print(groups)
```

Output:

```text
{'CSE': ['Arun', 'Anu'], 'ECE': ['Priya']}
```

### No value: `None` instead of `Optional`

```python
def find(id):
    if id == 1:
        return "Arun"
    return None

for id in [1, 2]:
    name = find(id)
    if name is None:            # always check with "is None"
        print("not found")
    else:
        print(name)
```

Output:

```text
Arun
not found
```

## Part C: Type hints instead of generics

A Python list can hold any type, so generics are not needed. **Type hints** tell the reader which type you expect. Python does **not** check them while running.

```python
class Box:
    def __init__(self, item: str):
        self.item = item

    def get(self) -> str:
        return self.item

a = Box("hello")
b = Box(10)                  # wrong type, but Python doesn't complain
print(a.get(), b.get())

names: list[str] = ["Arun", "Priya"]
print(names)
```

Output:

```text
hello 10
['Arun', 'Priya']
```

Tools such as `mypy` and VS Code read the hints and warn you.

## Java vs Python

| | Java | Python |
|---|---|---|
| Thread | `extends Thread` or `Runnable` | `threading.Thread` or `target=function` |
| Lock | `synchronized` | `with lock:` |
| Real parallel threads? | Yes | Not for calculations, because of the GIL |
| Lambda | `n -> n * n` | `lambda n: n * n` (one expression only) |
| Streams | `.stream().filter().map()` | A comprehension |
| No value | `Optional<T>`, `null` | `None` |
| Generics | `Box<String>`, checked by the compiler | Type hints, not checked while running |

## Interview questions
1. **What is the GIL?** A lock that lets only one thread run Python code at a time.
2. **Are threads useless in Python?** No. They help when the work is waiting: network, files, database.
3. **Threading vs multiprocessing?** Threads share memory, good for I/O. Processes have their own memory and GIL, good for calculations.
4. **Is `count += 1` thread-safe?** No, not even with the GIL. Use a `Lock`.
5. **What is a deadlock?** Two threads each wait forever for the other's lock. Always take locks in the same order.
6. **What is a lambda?** A small function without a name, with one expression.
7. **Are type hints checked while running?** No. They are for people and tools.

## Try yourself
1. From a list of names, get those longer than 4 letters, in uppercase.
2. Write a `BankAccount` class whose `withdraw` is safe when two threads call it.
