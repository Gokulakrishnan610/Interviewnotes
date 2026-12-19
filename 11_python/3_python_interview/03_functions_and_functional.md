# 03 – Functions, Closures, Decorators, Generators

**1. Is Python pass by value or pass by reference?**
Neither exactly: **pass by object reference** ("pass by assignment"). The function gets a new name for the **same object**.
- Mutating a mutable argument is seen by the caller.
- **Reassigning** the parameter is not.

```python
def change(lst, n):
    lst.append(4)      # mutates the caller's list
    lst = [0]          # only rebinds the local name
    n += 1             # ints are immutable: a new object

a = [1, 2, 3]
x = 10
change(a, x)
print(a, x)
```

Output:

```text
[1, 2, 3, 4] 10
```

**2. Types of arguments?**

```python
def f(a, b=2, *args, key, **kwargs):
    print(a, b, args, key, kwargs)

f(1, 5, 6, 7, key="k", extra=True)
```

Output:

```text
1 5 (6, 7) k {'extra': True}
```

| Kind | Meaning |
|---|---|
| positional | `a` |
| default | `b=2` |
| `*args` | extra positional args, as a **tuple** |
| keyword-only | after `*args` (or a bare `*`): must be passed as `key=...` |
| `**kwargs` | extra keyword args, as a **dict** |
| positional-only | before a `/`: `def f(a, /, b)` |

**3. The mutable default argument trap?**
Default values are created **once**, when the function is defined, not on every call.

```python
def add(x, items=[]):
    items.append(x)
    return items

print(add(1), add(2))

def add_fixed(x, items=None):
    if items is None:
        items = []
    items.append(x)
    return items

print(add_fixed(1), add_fixed(2))
```

Output:

```text
[1, 2] [1, 2]
[1] [2]
```

**4. What is a lambda?** A small **anonymous** function with one expression: `lambda x: x * 2`. Mostly used as a `key` for `sorted`, `max`, `min`, or with `map`/`filter`.

**5. `map`, `filter`, `reduce`?**

```python
from functools import reduce

a = [1, 2, 3, 4, 5]
print(list(map(lambda x: x * x, a)))
print(list(filter(lambda x: x % 2, a)))
print(reduce(lambda acc, x: acc * x, a))
```

Output:

```text
[1, 4, 9, 16, 25]
[1, 3, 5]
120
```

`map` and `filter` return **lazy iterators** in Python 3. Comprehensions are usually clearer.

**6. What are comprehensions?** A short way to build lists, sets, dicts and generators.

```python
print([x * x for x in range(6) if x % 2 == 0])
print({w: len(w) for w in ["hi", "zoho"]})
print({c for c in "banana"} == set("ban"))
print(sum(x for x in range(5)))
```

Output:

```text
[0, 4, 16]
{'hi': 2, 'zoho': 4}
True
10
```

**7. What is an iterable vs an iterator?**
- **Iterable:** anything you can loop over; it has `__iter__` (list, str, dict, file).
- **Iterator:** the object that **remembers the position**; it has `__next__` and raises `StopIteration` at the end. `iter(iterable)` gives one. An iterator can be used **once**.

```python
it = iter([10, 20])
print(next(it), next(it))
try:
    next(it)
except StopIteration:
    print("StopIteration")
```

Output:

```text
10 20
StopIteration
```

**8. What is a generator?** A function with `yield`. Calling it returns an iterator that runs the body **lazily**: up to the next `yield`, pauses, and resumes there on the next `next()`. It uses O(1) memory, even for huge or infinite sequences.

```python
def count_up(n):
    i = 1
    while i <= n:
        yield i
        i += 1

g = count_up(3)
print(next(g), list(g))
squares = (x * x for x in range(10 ** 9))     # generator expression: nothing computed yet
print(next(squares), next(squares), next(squares))
```

Output:

```text
1 [2, 3]
0 1 4
```

**9. `yield` vs `return`?** `return` ends the function and gives one value. `yield` gives a value and **pauses**, keeping local variables for the next call. `yield from other` yields everything from another iterable.

**10. What is a closure?** An inner function that **remembers** variables from the enclosing function, even after that function has returned.

```python
def make_counter():
    count = 0
    def inc():
        nonlocal count
        count += 1
        return count
    return inc

c = make_counter()
print(c(), c(), c())
```

Output:

```text
1 2 3
```

**11. The late-binding closure trap?**

```python
funcs = [lambda: i for i in range(3)]
print([f() for f in funcs])
funcs = [lambda i=i: i for i in range(3)]      # fix: capture the value now
print([f() for f in funcs])
```

Output:

```text
[2, 2, 2]
[0, 1, 2]
```

Closures look up `i` when **called**, and by then the loop has finished with `i = 2`.

**12. What is a decorator?** A function that takes a function and returns a new function that adds behaviour (logging, timing, caching, checking login). `@deco` above `def f` means `f = deco(f)`.

```python
import functools

def shout(func):
    @functools.wraps(func)            # keeps the name and docstring of func
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result.upper()
    return wrapper

@shout
def greet(name):
    return "hello " + name

print(greet("zoho"), greet.__name__)
```

Output:

```text
HELLO ZOHO greet
```

**13. A decorator that takes arguments?** Add one more level: a function that returns the decorator.

```python
def repeat(n):
    def deco(func):
        def wrapper(*args):
            for _ in range(n):
                func(*args)
        return wrapper
    return deco

@repeat(2)
def hi(name):
    print("hi", name)

hi("GK")
```

Output:

```text
hi GK
hi GK
```

**14. Name some built-in decorators.** `@staticmethod`, `@classmethod`, `@property`, `@functools.cache` / `@lru_cache`, `@functools.wraps`, `@dataclass`, `@abstractmethod`.

**15. What are first-class functions?** Functions are objects: you can store them in variables, lists and dicts, pass them as arguments and return them. That is what makes decorators and callbacks possible.

**16. What does `*` do in a call?** It **unpacks**: `print(*[1, 2, 3])` is `print(1, 2, 3)`; `f(**{"a": 1})` is `f(a=1)`. Also `first, *rest = [1, 2, 3]`.

**17. What are type hints? Are they enforced?** `def add(a: int, b: int) -> int:`. They are **not** enforced at run time; they help editors and tools such as **mypy** catch mistakes.

**18. What is recursion's limit in Python?** About 1000 calls by default (`sys.getrecursionlimit()`); going deeper raises `RecursionError`. Python has no tail-call optimisation. Raise the limit with `sys.setrecursionlimit`, or rewrite as a loop.
