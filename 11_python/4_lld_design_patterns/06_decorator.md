# 06 – Decorator Pattern

**Family:** Structural · **Practice:** [NeetCode – Decorator](https://neetcode.io/problems/decorator/question)

## Real-world scenarios
> **In short:** use a Decorator to **add features to an object at run time** by wrapping it, instead of making a subclass for every combination.

1. **Coffee or pizza add-ons.** Milk, sugar, extra shot: each adds to the price and description.
2. **Text processing.** Trim, then lowercase, then remove bad words: each wrapper does one job.
3. **Logging, timing, caching, retry, login checks** around functions (web frameworks do this everywhere: `@app.route`, `@login_required`).
4. **Data streams.** Compress, then encrypt, then buffer.

## 1. The problem
With subclasses, every combination needs its own class: `CoffeeWithMilk`, `CoffeeWithSugar`, `CoffeeWithMilkAndSugar`, ... With 4 add-ons that is 16 classes. This is called **class explosion**.

## 2. The idea
> **Decorator:** an object with the **same interface** as the one it wraps. It passes the call on and adds something before or after.

```mermaid
classDiagram
    class Coffee {
        <<abstract>>
        +cost() int
        +desc() str
    }
    class Filter
    class AddOn {
        <<abstract>>
        -inner Coffee
    }
    class Milk
    class Sugar
    Coffee <|-- Filter
    Coffee <|-- AddOn
    AddOn <|-- Milk
    AddOn <|-- Sugar
    AddOn o-- Coffee : wraps
```

## 3. Classic code: object decorators

```python
from abc import ABC, abstractmethod

class Coffee(ABC):
    @abstractmethod
    def cost(self): ...
    @abstractmethod
    def desc(self): ...

class Filter(Coffee):
    def cost(self): return 30
    def desc(self): return "Filter coffee"

class AddOn(Coffee):                     # the base decorator: same interface, wraps a Coffee
    def __init__(self, inner):
        self.inner = inner

class Milk(AddOn):
    def cost(self): return self.inner.cost() + 10
    def desc(self): return self.inner.desc() + " + milk"

class Sugar(AddOn):
    def cost(self): return self.inner.cost() + 5
    def desc(self): return self.inner.desc() + " + sugar"

class ExtraShot(AddOn):
    def cost(self): return self.inner.cost() + 20
    def desc(self): return self.inner.desc() + " + extra shot"

orders = [Filter(), Milk(Filter()), Sugar(Milk(Filter())), ExtraShot(Milk(Milk(Filter())))]
for c in orders:
    print(f"{c.desc():45} Rs.{c.cost()}")
```

Output:

```text
Filter coffee                                 Rs.30
Filter coffee + milk                          Rs.40
Filter coffee + milk + sugar                  Rs.45
Filter coffee + milk + milk + extra shot      Rs.70
```

Three add-on classes give every combination, in any order, even twice.

## 4. The Pythonic way: function decorators (`@`)
Python has decorator **syntax** for wrapping functions. `@timer` above `def f` means `f = timer(f)`. This is the same idea applied to functions.

```python
import functools

def log_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"calling {func.__name__}{args}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result}")
        return result
    return wrapper

def retry(times):                         # a decorator with arguments
    def deco(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except ConnectionError as e:
                    print(f"attempt {attempt} failed: {e}")
            raise ConnectionError("gave up")
        return wrapper
    return deco

calls = {"n": 0}

@retry(3)
@log_calls                                # stacked: retry(log_calls(fetch))
def fetch(user_id):
    calls["n"] += 1
    if calls["n"] < 3:
        raise ConnectionError("timeout")
    return {"id": user_id, "name": "GK"}

print(fetch(7))
```

Output:

```text
calling fetch(7,)
attempt 1 failed: timeout
calling fetch(7,)
attempt 2 failed: timeout
calling fetch(7,)
fetch returned {'id': 7, 'name': 'GK'}
{'id': 7, 'name': 'GK'}
```

Decorators stack **bottom-up**: `log_calls` wraps `fetch` first, then `retry` wraps that.

**A login check, like web frameworks do:**

```python
import functools

current_user = {"name": "GK", "role": "student"}

def requires(role):
    def deco(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            if current_user["role"] != role:
                return f"403: {func.__name__} needs {role}"
            return func(*args, **kwargs)
        return wrapper
    return deco

@requires("admin")
def delete_student(sid):
    return f"deleted {sid}"

print(delete_student(5))
current_user["role"] = "admin"
print(delete_student(5))
```

Output:

```text
403: delete_student needs admin
deleted 5
```

## 5. When to use it

| Pros | Cons |
|---|---|
| Add features at run time, in any combination | Many small wrappers can be hard to debug |
| Each wrapper has one job (Single Responsibility) | Order of wrapping matters |
| No change to the wrapped class (Open/Closed) | Identity checks (`is`, `type`) see the wrapper, not the original |

**In Python itself:** `@functools.cache`, `@lru_cache`, `@property`, `@staticmethod`, `@classmethod`, `@dataclass`, `@contextmanager`; `io.BufferedReader` wraps a raw file object.

## 6. Interview questions
1. **Decorator pattern vs Python's `@decorator`?** The pattern wraps **objects** behind the same interface; `@` syntax wraps **functions or classes**. Same idea: add behaviour without changing the original.
2. **Why `functools.wraps`?** It copies `__name__`, `__doc__` and so on from the original, so logs and debugging show the real name.
3. **Decorator vs inheritance?** Inheritance is fixed at coding time and causes class explosion; decorators combine at run time.
4. **Decorator vs Proxy?** Decorator adds behaviour; Proxy controls access (lazy loading, permission, caching) and usually creates the real object itself.

## 7. Try yourself
1. Add a `Whipped cream` add-on (+Rs.15) and order filter coffee with milk and cream.
2. Write a `@timer` decorator that prints how long a function took (use `time.perf_counter`).
