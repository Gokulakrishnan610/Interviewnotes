# 07 – Rapid-Fire Revision (80 one-line answers)

Read this the night before. Each answer is one line.

## Basics
1. **Who created Python, and when?** Guido van Rossum, first released in 1991.
2. **Compiled or interpreted?** Compiled to bytecode, then interpreted by the PVM.
3. **Default implementation?** CPython.
4. **Dynamic typing?** Types belong to objects, not to variables.
5. **Strong typing?** No silent type mixing: `"5" + 5` is a `TypeError`.
6. **Indentation?** It defines blocks; 4 spaces by convention.
7. **Comments?** `#` for one line; a docstring `"""..."""` documents a module, class or function.
8. **What is `None`?** The single "no value" object, of type `NoneType`.
9. **`pass`?** A statement that does nothing; a placeholder.
10. **Keywords count?** About 35 (`import keyword; keyword.kwlist`).
11. **`input()` returns?** Always a `str`.
12. **`/` vs `//`?** True division (float) vs floor division.
13. **`**`?** Power: `2 ** 10 = 1024`.
14. **Max int?** No limit (arbitrary precision).
15. **Falsy values?** `False, None, 0, 0.0, "", [], (), {}, set(), range(0)`.
16. **`is` vs `==`?** Identity vs value.
17. **Ternary?** `a if cond else b`.
18. **`switch`?** `match`/`case` since 3.10.
19. **Swap two variables?** `a, b = b, a`.
20. **`id()`?** The object's identity (its memory address in CPython).

## Data types
21. **Mutable types?** list, dict, set, bytearray, user objects.
22. **Immutable types?** int, float, bool, str, tuple, frozenset, bytes.
23. **List vs tuple?** Mutable vs immutable; a tuple can be a dict key.
24. **List vs array?** A list holds any objects (pointers); `array`/NumPy hold raw numbers compactly.
25. **Dict ordered?** Yes, insertion order since 3.7.
26. **Dict lookup time?** O(1) average.
27. **Hashable?** Has a hash that never changes; can be a key or set item.
28. **Empty set?** `set()`; `{}` is a dict.
29. **`append` vs `extend`?** Add one item vs add every item of an iterable.
30. **`remove` vs `pop` vs `del`?** By value vs by index (returns it) vs by index or slice (statement).
31. **Reverse a list?** `a.reverse()` (in place), `a[::-1]` (copy), `reversed(a)` (iterator).
32. **Sort stability?** Stable (Timsort).
33. **`sort` vs `sorted`?** In place, returns `None` vs new list from any iterable.
34. **Strings immutable?** Yes; methods return new strings.
35. **Join a list of strings?** `"sep".join(lst)`.
36. **Count characters?** `collections.Counter(s)`.
37. **Default dict value?** `d.get(k, default)`, `setdefault`, or `defaultdict`.
38. **Merge dicts?** `d1 | d2` (3.9+) or `{**d1, **d2}`.
39. **Shallow vs deep copy?** Copies the outer container vs copies everything.
40. **Why `[[0]*3]*3` is wrong?** Three references to the same inner list.

## Functions
41. **Argument passing?** By object reference.
42. **`*args` / `**kwargs`?** Extra positional (tuple) / extra keyword (dict) arguments.
43. **Mutable default trap?** Defaults are created once; use `None` instead.
44. **Lambda?** A one-expression anonymous function.
45. **Closure?** An inner function that remembers enclosing variables.
46. **Decorator?** A function that wraps another to add behaviour; `@d` means `f = d(f)`.
47. **`functools.wraps`?** Keeps the wrapped function's name and docstring.
48. **Generator?** A function with `yield`; lazy and single-use.
49. **Iterator protocol?** `__iter__` and `__next__`, ending with `StopIteration`.
50. **List comprehension vs generator expression?** `[...]` builds the whole list; `(...)` yields lazily.
51. **LEGB?** Local, Enclosing, Global, Built-in.
52. **`global` / `nonlocal`?** Assign to a module-level / enclosing-function variable.
53. **Recursion limit?** About 1000; `sys.setrecursionlimit`.
54. **Memoise in one line?** `@functools.cache`.
55. **`map`/`filter` return?** Lazy iterators.

## OOP
56. **`self`?** The current object, passed automatically.
57. **Constructor?** `__init__` initialises; `__new__` creates.
58. **Private members?** By convention `_x`; `__x` gets name mangling.
59. **`@staticmethod` vs `@classmethod`?** Gets nothing vs gets `cls`.
60. **`@property`?** A method used like an attribute, with an optional setter.
61. **Multiple inheritance?** Supported; order by MRO (C3).
62. **`super()`?** Calls the next class in the MRO.
63. **Overloading?** Not by signature; use defaults or `*args`.
64. **Abstract class?** `ABC` + `@abstractmethod`.
65. **`__str__` vs `__repr__`?** For users vs for developers.
66. **Duck typing?** Behaviour matters, not type.
67. **Dataclass?** Auto `__init__`, `__repr__`, `__eq__` from fields.
68. **`__slots__`?** Fixed attributes, no `__dict__`, less memory.

## Errors, files, modules
69. **Exception hierarchy root?** `BaseException`; catch `Exception`, not everything.
70. **`try/except/else/finally`?** `else` runs if there was no exception; `finally` always runs.
71. **Raise your own?** `class MyError(Exception): pass` then `raise MyError("msg")`.
72. **`with open(...)`?** Closes the file automatically, even on errors.
73. **Read a big file?** `for line in f:`, one line at a time.
74. **`if __name__ == "__main__"`?** Runs only when the file is executed, not imported.
75. **Module imported twice?** Runs once; cached in `sys.modules`.
76. **venv?** An isolated environment per project.

## Concurrency and memory
77. **GIL?** Only one thread runs Python bytecode at a time.
78. **CPU-bound parallelism?** `multiprocessing` / `ProcessPoolExecutor`.
79. **Many I/O tasks?** `asyncio` or threads.
80. **Memory management?** Private heap, reference counting, plus a generational cycle collector.
