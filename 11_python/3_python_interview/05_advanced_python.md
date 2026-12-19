# 05 – Advanced: GIL, Concurrency, Context Managers, Modules

**1. What is the GIL?** The **Global Interpreter Lock** in CPython lets only **one thread run Python bytecode at a time**. It keeps reference counting safe and simple.
- **I/O-bound** work (network, files, sleeping) still benefits from threads, because the GIL is released while waiting.
- **CPU-bound** work doesn't speed up with threads; use **multiprocessing**.
- Python 3.13 has an experimental "free-threaded" build without the GIL.

**2. Threading vs multiprocessing vs asyncio?**

| | How | Best for | Shares memory? |
|---|---|---|---|
| `threading` | many threads, one process, GIL | I/O-bound, a few dozen tasks | yes (needs locks) |
| `multiprocessing` | many processes, each with its own interpreter and GIL | CPU-bound (maths, image processing) | no (sends data by pickling) |
| `asyncio` | one thread, an event loop, `async`/`await` | thousands of I/O tasks (web servers, scrapers) | yes, but switches only at `await` |

```python
import asyncio

async def job(name, delay):
    await asyncio.sleep(delay)        # waiting lets other tasks run
    return name

async def main():
    results = await asyncio.gather(job("slow", 0.02), job("fast", 0.01))
    print(results)

asyncio.run(main())
```

Output:

```text
['slow', 'fast']
```

`gather` returns results in the order the tasks were **given**, even though "fast" finished first.

**3. What is a race condition? How do you fix it?** Two threads update the same data and the steps interleave, so an update is lost. Fix it with a `threading.Lock`:

```python
import threading

count = 0
lock = threading.Lock()

def work():
    global count
    for _ in range(100000):
        with lock:                    # only one thread at a time in here
            count += 1

threads = [threading.Thread(target=work) for _ in range(4)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print(count)
```

Output:

```text
400000
```

**4. What is `concurrent.futures`?** An easy pool API: `ThreadPoolExecutor` and `ProcessPoolExecutor` with `executor.map(func, items)` or `submit`. Usually the simplest way to run things in parallel.

**5. What is a context manager?** An object used with `with` that sets something up and **always** cleans up, even on an exception: files, locks, database connections. It has `__enter__` and `__exit__`.

```python
from contextlib import contextmanager

class Timer:
    def __enter__(self):
        print("start")
        return self
    def __exit__(self, exc_type, exc, tb):
        print("end, error:", exc_type.__name__ if exc_type else None)
        return True                    # True = swallow the exception

with Timer():
    1 / 0

@contextmanager
def tag(name):
    print(f"<{name}>")
    yield
    print(f"</{name}>")

with tag("b"):
    print("bold")
```

Output:

```text
start
end, error: ZeroDivisionError
<b>
bold
</b>
```

**6. Module vs package vs library?**
- **Module:** one `.py` file.
- **Package:** a folder of modules (traditionally with `__init__.py`).
- **Library:** a collection of packages you install, such as `requests`.

**7. How does `import` work?**
1. Python checks `sys.modules`, the cache: a module is executed only **once** per process.
2. If it isn't cached, Python searches `sys.path`: the script's folder, then `PYTHONPATH`, then the standard library and site-packages.
3. It runs the module's code and binds the name.

**8. What is a circular import and how do you fix it?** `a.py` imports `b` and `b.py` imports `a`, so one module sees the other half-built. Fix it by moving shared code into a third module, importing inside the function, or restructuring.

**9. `import x` vs `from x import y` vs `import *`?** `import math` → `math.sqrt` (clear origin). `from math import sqrt` → `sqrt` (shorter). `from math import *` pollutes the namespace and hides where names come from: avoid it.

**10. What are pip and a virtual environment?** **pip** installs packages from PyPI. A **venv** is an isolated folder with its own Python and packages, so projects don't clash on versions.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install requests
pip freeze > requirements.txt
```

**11. What is pickling?** `pickle` turns Python objects into bytes (serialisation) and back. Never unpickle data from an untrusted source: it can run code. Use `json` for data exchange.

**12. What is monkey patching?** Changing a class or module at run time, for example replacing a function in tests. Powerful but confusing; use it sparingly (`unittest.mock.patch` is the safe way in tests).

**13. How do you handle very large files?** Iterate line by line (`for line in f`), which keeps one line in memory at a time. Use generators for pipelines, and `csv` / `json` modules for parsing. Don't use `read()` or `readlines()` on huge files.

**14. How do you measure and improve speed?**
- Measure with `timeit` (small snippets) and `cProfile` (whole programs).
- Then improve:
  - use the right data structure (set/dict lookups);
  - prefer built-ins (`sum`, `sorted`, `join`) and comprehensions;
  - avoid repeated work (`@cache`);
  - use NumPy for numbers, multiprocessing for CPU-bound work, PyPy.

**15. What is the walrus operator?** `:=` assigns inside an expression (3.8+): `while (line := input()) != "end":`.

**16. What is structural pattern matching?** `match`/`case` (3.10+), which can match shapes as well as values: `case [x, y]:`, `case {"type": "user", "name": name}:`, `case Point(x=0):`. See [Conditions](../1_core_python/06_conditions.md).

**17. What are f-strings and their tricks?** `f"{name!r}"` (repr), `f"{x=}"` (prints `x=5`, 3.8+), `f"{pi:.2f}"`, `f"{n:,}"` (1,000,000), `f"{n:>8}"` (right-align), `f"{n:08b}"` (8-digit binary).

```python
x = 255
pi = 3.14159
print(f"{x=}", f"{pi:.2f}", f"{1000000:,}", f"{x:08b}", f"{x:x}", f"[{'hi':>5}]")
```

Output:

```text
x=255 3.14 1,000,000 11111111 ff [   hi]
```

**18. What is `__pycache__`, and is it safe to delete?** It holds compiled `.pyc` bytecode. Yes, it is safe to delete; Python rebuilds it.

**19. What are `*.pyi`, `typing.Optional`, `Union` and `Any`?** Type hints. `Optional[int]` means `int | None`. `.pyi` files are type stubs. These matter only to type checkers.

**20. Python's main strengths and weaknesses, in one answer?**
- **Strengths:** easy to read and write, huge standard library and ecosystem (web, data, AI), fast to develop in, cross-platform.
- **Weaknesses:** slower than compiled languages, the GIL limits CPU threads, higher memory use per object, dynamic typing errors show up only at run time, weak on mobile.
