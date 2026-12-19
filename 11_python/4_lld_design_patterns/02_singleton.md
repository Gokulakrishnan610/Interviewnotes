# 02 – Singleton Pattern

**Family:** Creational · **Practice:** [NeetCode – Singleton](https://neetcode.io/problems/singleton/question)

## Real-world scenarios
> **In short:** use a Singleton when there must be **exactly one** object and everyone must share it.

1. **App configuration.** Settings are loaded once from a file, and every module reads the same object.
2. **Logger.** One logger writes to one file, so lines don't get mixed up.
3. **Database connection pool.** One pool shared by the whole app.
4. **Cache.** One in-memory cache, so every part of the app sees the same data.

**Don't use it** just to have a global variable: singletons make testing harder, because every test shares the same state.

## 1. The problem

```python
class Config:
    def __init__(self):
        print("loading config file...")   # slow, and should happen once

a = Config()
b = Config()
print(a is b)
```

Output:

```text
loading config file...
loading config file...
False
```

Two objects, the file loaded twice, and a change made through `a` isn't seen through `b`.

## 2. The idea
> **Singleton:** a class that allows **only one instance** and gives a global way to reach it.

```mermaid
classDiagram
    class Config {
        -_instance$ Config
        +settings dict
        +__new__(cls) Config
        +get(key) str
    }
    Config --> Config : returns the same _instance
```

## 3. Classic code: override `__new__`
In Python, `__new__` creates the object, so that's where you stop a second one being made.

```python
class Config:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            print("loading config file...")
            cls._instance = super().__new__(cls)
            cls._instance.settings = {"db": "mysql", "debug": False}
        return cls._instance

    def get(self, key):
        return self.settings[key]

a = Config()
b = Config()
a.settings["debug"] = True
print(a is b, b.get("debug"), id(a) == id(b))
```

Output:

```text
loading config file...
True True True
```

**Why not put the loading in `__init__`?** `__init__` runs on **every** `Config()` call, even when `__new__` returns the old object, so it would reload each time.

## 4. Thread-safe version (double-checked locking)
Two threads could both see `_instance is None` at the same moment. A lock fixes that.

```python
import threading

class Logger:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls):
        if cls._instance is None:                 # fast check without the lock
            with cls._lock:
                if cls._instance is None:         # check again inside the lock
                    cls._instance = super().__new__(cls)
                    cls._instance.lines = []
        return cls._instance

    def log(self, msg):
        self.lines.append(msg)

def worker(n):
    Logger().log(f"thread {n}")

threads = [threading.Thread(target=worker, args=(i,)) for i in range(5)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print(len(Logger().lines), len({id(Logger()) for _ in range(100)}))
```

Output:

```text
5 1
```

## 5. The Pythonic ways
**(a) A module is already a singleton.** Python imports a module once and caches it in `sys.modules`, so a module-level object is shared by everyone:

```python
# config.py
settings = {"db": "mysql"}

# anywhere else
import config
config.settings["db"]
```

**(b) A decorator that remembers the one instance**, and **(c) `functools.cache` on a getter function**:

```python
import functools

def singleton(cls):
    instances = {}
    @functools.wraps(cls)
    def get(*args, **kwargs):
        if cls not in instances:
            instances[cls] = cls(*args, **kwargs)
        return instances[cls]
    return get

@singleton
class Cache:
    def __init__(self):
        self.data = {}

Cache().data["user:1"] = "GK"
print(Cache().data, Cache() is Cache())

class Pool:
    pass

@functools.cache
def get_pool():
    return Pool()

print(get_pool() is get_pool())
```

Output:

```text
{'user:1': 'GK'} True
True
```

## 6. When to use it

| Pros | Cons |
|---|---|
| One shared object, created once | Hidden global state: harder to test |
| Saves memory and set-up time | Thread-safety needs care |
| Lazy: created only when first needed | Hides dependencies (better to pass objects in) |

**In Python itself:** `None`, `True`, `False`, `...` (Ellipsis) are singletons; every imported module; `logging.getLogger("app")` returns the same logger for the same name.

## 7. Interview questions
1. **How do you make a singleton in Python?** Override `__new__`, use a decorator, or just use a module-level object.
2. **Why is `__init__` a trap here?** It runs on every call even when the same object is returned.
3. **Is it thread-safe?** Not by default; use a lock with double-checking.
4. **Singleton vs a module with functions?** A singleton is an object: it can inherit, be passed around and be replaced in tests. A module is simpler and is the usual Python answer.
5. **Why do people call Singleton an anti-pattern?** Global state, hidden dependencies, hard to test in parallel.

## 8. Try yourself
1. Make a `Counter` singleton with `increment()`; call it from two functions and check the total.
2. Turn the parking lot into a singleton (only one lot in the app).
