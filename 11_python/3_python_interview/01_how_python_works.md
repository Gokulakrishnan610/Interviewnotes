# 01 – How Python Works Inside

Simple questions, simple answers. Every code snippet here was run on Python 3.12.

```mermaid
flowchart LR
    A["hello.py (source)"] --> B[Compiler]
    B --> C["Bytecode (.pyc in __pycache__)"]
    C --> D["PVM: Python Virtual Machine"]
    D --> E[Output]
```

**1. Is Python compiled or interpreted?**
Both. CPython first **compiles** your source to **bytecode**, then the **Python Virtual Machine (PVM)** **interprets** that bytecode one instruction at a time. People call it "interpreted" because there is no separate compile step you run yourself.

**2. What is CPython? Are there other Pythons?**
CPython is the standard implementation, written in C (the one from python.org). Others: **PyPy** (has a JIT, often much faster), **Jython** (runs on the JVM), **IronPython** (.NET), **MicroPython** (microcontrollers).

**3. What is a `.pyc` file?**
Saved bytecode of an imported module, stored in `__pycache__/`. Next time, Python skips compiling if the source didn't change. The main script you run is not saved as `.pyc`.

**4. How can I see the bytecode?**

```python
import dis

def add(a, b):
    return a + b

dis.dis(add)
```

It prints instructions such as `LOAD_FAST a`, `LOAD_FAST b`, `BINARY_OP +`, `RETURN_VALUE`.

**5. Python is dynamically typed and strongly typed. What does that mean?**
- **Dynamic:** a variable has no fixed type; the type belongs to the **object**. `x = 5` then `x = "hi"` is fine.
- **Strong:** Python won't silently mix types. `"5" + 5` raises `TypeError` (JavaScript would give `"55"`).

**6. What is a variable in Python, really?**
A **name** that points to an object. `a = [1, 2]; b = a` makes two names for **one** list; changing `b` changes what `a` sees.

```python
a = [1, 2]
b = a
b.append(3)
print(a, a is b)
```

Output:

```text
[1, 2, 3] True
```

**7. Everything is an object. What does every object have?**
An **identity** (`id(x)`, its address in CPython, which never changes), a **type** (`type(x)`) and a **value**.

**8. Mutable vs immutable?**

| Immutable (can't change in place) | Mutable (can change in place) |
|---|---|
| `int`, `float`, `bool`, `str`, `tuple`, `frozenset`, `bytes` | `list`, `dict`, `set`, `bytearray`, your own class objects |

"Changing" an immutable object really makes a **new** object:

```python
s = "hi"
before = id(s)
s += "!"
print(s, id(s) == before)
t = [1]
before = id(t)
t += [2]
print(t, id(t) == before)
```

Output:

```text
hi! False
[1, 2] True
```

**9. `is` vs `==`?**
`==` compares **values** (calls `__eq__`). `is` compares **identity** (the same object). Use `is` only for `None`, `True`, `False`: `if x is None`.

```python
a = [1, 2]
b = [1, 2]
print(a == b, a is b)
```

Output:

```text
True False
```

**10. What is integer caching / interning?**
CPython keeps **one** shared object for each small integer from **−5 to 256**, and **interns** many short, identifier-like strings. So `is` may be `True` for them by accident. Never rely on it.

```python
a = 256
b = 256
print(a is b)
x = int("1000")
y = int("1000")
print(x is y, x == y)
```

Output:

```text
True
False True
```

**11. How does Python manage memory?**
- All objects live in a private **heap** managed by Python.
- Small objects come from CPython's own allocator (**pymalloc**), which keeps pools of fixed-size blocks.
- Freeing is done mainly by **reference counting**, plus a **cyclic garbage collector**.

**12. What is reference counting?**
Each object counts how many references point to it. When the count drops to 0, it is freed **immediately**. `sys.getrefcount(x)` shows it (one higher than you expect, because passing `x` to the function adds a reference).

**13. Then why does Python also need a garbage collector?**
For **reference cycles**: `a.other = b; b.other = a`. When nothing else refers to them, each still has a count of 1, so reference counting never frees them. The `gc` module finds and frees such unreachable groups. It uses **3 generations** (0, 1, 2): new objects are checked often, long-lived ones rarely.

**14. What does `del x` do?**
It deletes the **name** `x`, not the object. The object is freed only when its reference count reaches 0.

**15. What is the LEGB rule?**
The order Python looks up a name: **L**ocal → **E**nclosing function → **G**lobal (module) → **B**uilt-in.

```python
x = "global"

def outer():
    x = "enclosing"
    def inner():
        print(x)
    inner()

outer()
print(len)
```

Output:

```text
enclosing
<built-in function len>
```

**16. `global` vs `nonlocal`?**
`global x` lets a function **assign** to the module-level `x`. `nonlocal x` lets an inner function assign to the enclosing function's `x`. Reading needs neither; only assigning does.

**17. Why does this give `UnboundLocalError`?**

```python
count = 0

def bump():
    try:
        count += 1
    except UnboundLocalError as e:
        print("UnboundLocalError:", e)

bump()
```

Output:

```text
UnboundLocalError: cannot access local variable 'count' where it is not associated with a value
```

Because `count` is **assigned** inside the function, Python treats it as local for the **whole** function, so reading it before assignment fails. Fix: `global count`.

**18. What is `if __name__ == "__main__":` for?**
`__name__` is `"__main__"` when the file is **run directly**, and the module's name when it is **imported**. Code under that `if` runs only when the file is run, not when imported (for example tests or a `main()` call).

**19. What is PEP 8?**
Python's style guide: 4-space indents, `snake_case` for functions and variables, `CamelCase` for classes, `UPPER_CASE` for constants, lines around 79–99 characters, two blank lines between top-level functions.

**20. What is the Zen of Python?**
Design rules printed by `import this`. The most quoted: "Readability counts", "Simple is better than complex", "There should be one obvious way to do it".

**21. Python 2 vs Python 3 (still asked)?**
In Python 3: `print` is a function, `/` gives a float (`7 / 2 = 3.5`, use `//` for integer division), strings are Unicode by default, `range` is lazy, and `input()` always returns a string. Python 2 reached end of life in 2020.

**22. Why is Python slower than C or Java?**
It is dynamically typed (types are checked at run time for every operation), every value is a full object (even an `int`), it interprets bytecode (CPython has no full JIT; 3.13+ has an experimental one), and the GIL limits threads. Speed-ups: built-ins and libraries written in C (`sum`, `sorted`, NumPy), PyPy, or Cython.
