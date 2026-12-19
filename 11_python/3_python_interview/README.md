# Python Interview Questions (Part 3)

Parts 1 and 2 taught Python and DSA. This part is what interviewers **ask** about Python: how it works inside, data structure internals, functions and decorators, OOP, concurrency, and tricky output questions. The questions are simple and so are the answers; every code snippet was run on Python 3.12, and its real output is shown.

```mermaid
flowchart LR
    A[How Python works] --> B[Data structures inside]
    B --> C[Functions, closures, generators]
    C --> D[OOP questions]
    D --> E[GIL, concurrency, modules]
    E --> F[Guess the output]
    F --> G[Rapid fire]
```

| # | File | Most asked questions in it |
|---|---|---|
| 01 | [How Python works inside](01_how_python_works.md) | Compiled or interpreted, bytecode, PVM, mutable vs immutable, `is` vs `==`, integer cache, reference counting, GC, LEGB |
| 02 | [Data structures internals](02_data_structures_internals.md) | How list and dict work, Big-O tables, list vs tuple, hashable, shallow vs deep copy, Timsort, float precision |
| 03 | [Functions, closures, decorators, generators](03_functions_and_functional.md) | Pass by object reference, `*args`/`**kwargs`, mutable default trap, closures, decorators, `yield`, iterators |
| 04 | [OOP questions](04_oop_questions.md) | `__new__` vs `__init__`, class vs instance variables, static vs class methods, MRO, `super()`, dunder methods, dataclass, singleton |
| 05 | [Advanced Python](05_advanced_python.md) | GIL, threading vs multiprocessing vs asyncio, locks, context managers, imports, venv, f-string tricks |
| 06 | [Guess the output](06_guess_the_output.md) | 25 tricky snippets with answers |
| 07 | [Rapid-fire revision](07_rapid_fire.md) | 80 one-line answers for the night before |

**How to answer in the interview:** give the one-line answer first, then one example, then (only if asked) the internals. "A list is a dynamic array of pointers. For example, `append` is O(1) amortised because it keeps spare capacity."
