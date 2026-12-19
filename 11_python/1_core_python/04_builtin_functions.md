# 04 – Built-in Functions: Every One You Need

Built-in functions are always available: no `import` needed. Learn these **before** lists and strings, because every problem uses them. Each table shows the function, what it does, an example and the **real result** of running that example.

**How to read the Result column:** a plain value is what the example returns. `a = ...` means the example changed `a`. `prints ...` is what appeared on screen. `raises X` means the example gives that error.

## 1. Length, counting and ranges

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `len(x)` | Number of items in a list, string, tuple, set or dict. Use it everywhere: loop limits, last index `len(a) - 1` | `len([10, 20, 30])` | `3` |
| `len(x)` | On a string: number of characters | `len("zoho")` | `4` |
| `len(x)` | On a dict: number of keys | `len({"a": 1, "b": 2})` | `2` |
| `range(stop)` | 0, 1, ..., stop − 1. Use it in `for` loops | `list(range(5))` | `[0, 1, 2, 3, 4]` |
| `range(start, stop)` | start ... stop − 1 | `list(range(2, 6))` | `[2, 3, 4, 5]` |
| `range(start, stop, step)` | Jump by step | `list(range(1, 10, 3))` | `[1, 4, 7]` |
| `range(start, stop, -1)` | Count backwards (stop is not included) | `list(range(5, 0, -1))` | `[5, 4, 3, 2, 1]` |
| `range(len(a) - 1, -1, -1)` | Every index of a list, from the last to 0 | `list(range(4 - 1, -1, -1))` | `[3, 2, 1, 0]` |


## 2. sum, min, max, abs, round, pow, divmod

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `sum(iterable)` | Adds all numbers | `sum([4, 5, 6])` | `15` |
| `sum(iterable, start)` | Adds starting from start | `sum([4, 5, 6], 100)` | `115` |
| `min(a, b, ...)` | Smallest of the arguments | `min(7, 2, 9)` | `2` |
| `min(iterable)` | Smallest item of a list | `min([7, 2, 9])` | `2` |
| `min(iterable, key=f)` | Smallest by a rule. Use it for "shortest word" | `min(["apple", "fig", "kiwi"], key=len)` | `'fig'` |
| `min(empty)` | An empty list has no minimum | `min([])` | `raises ValueError: min() iterable argument is empty` |
| `min(iterable, default=v)` | Value to return when empty | `min([], default=-1)` | `-1` |
| `max(iterable)` | Largest item | `max([7, 2, 9])` | `9` |
| `max(iterable, key=f)` | Largest by a rule: "longest word" | `max(["apple", "fig", "kiwi"], key=len)` | `'apple'` |
| `max(string)` | Largest character (by Unicode code) | `max("zoho")` | `'z'` |
| `abs(x)` | Absolute value (distance from 0) | `abs(-7)` | `7` |
| `round(x)` | Nearest whole number. **Note:** halves go to the nearest even number | `[round(0.5), round(1.5), round(2.5)]` | `[0, 2, 2]` |
| `round(x, n)` | Round to n decimal places | `round(3.14159, 2)` | `3.14` |
| `pow(a, b)` | a to the power b, same as `a ** b` | `pow(2, 10)` | `1024` |
| `pow(a, b, m)` | (a ** b) % m, computed fast even for huge b | `pow(2, 100, 1000)` | `376` |
| `divmod(a, b)` | (a // b, a % b) in one call | `divmod(17, 5)` | `(3, 2)` |


## 3. Converting between types

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `int(x)` | String or float → int (a float is cut towards 0) | `int("42") + int(7.9)` | `49` |
| `int(x)` | Fails if the string is not a whole number | `int("4.5")` | `raises ValueError: invalid literal for int() with base 10: '4.5'` |
| `int(s, base)` | Read a number written in another base | `int("1011", 2)` | `11` |
| `int(s, 16)` | Hexadecimal string → int | `int("ff", 16)` | `255` |
| `float(x)` | → decimal number | `float("3.5")` | `3.5` |
| `float("inf")` | Infinity. Use it as a starting value for a minimum | `float("inf") > 10**18` | `True` |
| `str(x)` | Anything → its text | `str(123) + "!"` | `'123!'` |
| `bool(x)` | Truthiness: 0, "", [], {}, None are False | `[bool(0), bool(""), bool([]), bool("0"), bool([0])]` | `[False, False, False, True, True]` |
| `list(x)` | → a new list. A string becomes its characters | `list("abc")` | `['a', 'b', 'c']` |
| `tuple(x)` | → a tuple | `tuple([1, 2])` | `(1, 2)` |
| `set(x)` | → a set (duplicates removed, order not kept) | `sorted(set([3, 1, 3, 2]))` | `[1, 2, 3]` |
| `dict(pairs)` | List of (key, value) pairs → dict | `dict([("a", 1), ("b", 2)])` | `{'a': 1, 'b': 2}` |
| `bin(n)` | Binary text of n, with a 0b prefix | `bin(10)` | `'0b1010'` |
| `bin(n)[2:]` | Just the bits | `bin(10)[2:]` | `'1010'` |
| `oct(n)` | Octal text | `oct(8)` | `'0o10'` |
| `hex(n)` | Hexadecimal text | `hex(255)` | `'0xff'` |
| `format(n, "b")` | Binary without the prefix | `format(10, "b")` | `'1010'` |
| `format(n, "08b")` | Binary padded to 8 digits | `format(10, "08b")` | `'00001010'` |
| `ord(c)` | Character → its code number | `ord("A")` | `65` |
| `chr(n)` | Code number → character | `chr(97)` | `'a'` |
| `chr(ord(c) + k)` | Shift a letter. Use it for Caesar-cipher problems | `chr(ord("a") + 3)` | `'d'` |


## 4. Looping helpers

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `enumerate(iterable)` | Gives (index, item) pairs. Use it when you need both | `list(enumerate(["a", "b", "c"]))` | `[(0, 'a'), (1, 'b'), (2, 'c')]` |
| `enumerate(iterable, start)` | Start counting from start | `list(enumerate("xy", 1))` | `[(1, 'x'), (2, 'y')]` |
| `zip(a, b)` | Pairs items at the same position. Stops at the shorter one | `list(zip([1, 2, 3], "ab"))` | `[(1, 'a'), (2, 'b')]` |
| `zip(*matrix)` | Transpose a 2D list (rows become columns) | `[list(r) for r in zip(*[[1, 2, 3], [4, 5, 6]])]` | `[[1, 4], [2, 5], [3, 6]]` |
| `reversed(seq)` | Items from the end (returns an iterator) | `list(reversed([1, 2, 3]))` | `[3, 2, 1]` |
| `sorted(iterable)` | **New** sorted list; the original is unchanged | `sorted([3, 1, 2])` | `[1, 2, 3]` |
| `sorted(..., reverse=True)` | Largest first | `sorted([3, 1, 2], reverse=True)` | `[3, 2, 1]` |
| `sorted(..., key=f)` | Sort by a rule | `sorted(["bb", "a", "ccc"], key=len)` | `['a', 'bb', 'ccc']` |
| `sorted(..., key=lambda)` | Sort by two rules: length, then alphabet | `sorted(["bb", "a", "ab", "c"], key=lambda w: (len(w), w))` | `['a', 'c', 'ab', 'bb']` |
| `sorted(string)` | Characters of a string in order. Use it for anagrams | `sorted("listen") == sorted("silent")` | `True` |
| `map(f, iterable)` | Apply f to every item | `list(map(int, ["1", "2", "3"]))` | `[1, 2, 3]` |
| `map(int, input().split())` | The standard way to read numbers from one line | `list(map(int, "4 8 15".split()))` | `[4, 8, 15]` |
| `filter(f, iterable)` | Keep items where f is true | `list(filter(lambda x: x % 2 == 0, [1, 2, 3, 4]))` | `[2, 4]` |
| `any(iterable)` | True if **at least one** item is true | `any(x > 5 for x in [1, 7, 3])` | `True` |
| `all(iterable)` | True if **every** item is true | `all(x > 0 for x in [1, 7, 3])` | `True` |
| `all([])` | An empty list counts as "all true" | `all([])` | `True` |
| `iter(x), next(it)` | Walk an iterable one item at a time | `next(iter([10, 20]))` | `10` |
| `next(it, default)` | Default when nothing is left | `next(iter([]), "done")` | `'done'` |


## 5. Checking types and objects

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `type(x)` | The type of x | `type(3.0).__name__` | `'float'` |
| `isinstance(x, T)` | Is x of type T (or a subclass)? Preferred over type() == | `isinstance(5, int)` | `True` |
| `isinstance(x, (A, B))` | Is x any of these types? | `isinstance("5", (int, float))` | `False` |
| `id(x)` | A number unique to the object while it lives | `id([]) > 0` | `True` |
| `callable(x)` | Can x be called like a function? | `callable(len)` | `True` |
| `hash(x)` | Hash code; only immutable values have one | `hash("a") == hash("a")` | `True` |
| `hash(list)` | Lists are mutable, so they can't be dict keys or set items | `hash([1, 2])` | `raises TypeError: unhashable type: 'list'` |
| `dir(x)` | List of everything an object has. Use it to explore methods in an exam | `[m for m in dir(list) if not m.startswith("_")]` | `['append', 'clear', 'copy', 'count', 'extend', 'index', 'insert', 'pop', 'remove', 'reverse', 'sort']` |
| `help(x)` | Shows the documentation (works offline in the exam) | `callable(help)` | `True` |


## 6. Input and output

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `print(a, b)` | Prints values separated by a space, then a new line | `print(1, 2, 3)` | `prints 1 2 3` |
| `print(..., sep=s)` | Change what goes between values | `print(1, 2, 3, sep="-")` | `prints 1-2-3` |
| `print(..., end=s)` | Change what goes at the end (default "\n") | `print("a", end=""); print("b")` | `prints ab` |
| `print(*list)` | Print list items with spaces, no brackets | `print(*[1, 2, 3])` | `prints 1 2 3` |
| `print(*list, sep="")` | Print items joined with nothing | `print(*["a", "b", "c"], sep="")` | `prints abc` |
| `input()` | Reads one line as a **string** (without the newline). See page 02 | `callable(input)` | `True` |
| `eval(s)` | Runs a string as a Python expression. Don't use it on user input | `eval("2 + 3 * 4")` | `14` |


## Quick reference

| Need | Use |
|---|---|
| Number of items | `len(x)` |
| Loop over indexes | `for i in range(len(a))` |
| Loop with index and value | `for i, x in enumerate(a)` |
| Two lists together | `for x, y in zip(a, b)` |
| Sorted copy | `sorted(a)`; sort in place: `a.sort()` |
| Reverse copy | `a[::-1]` or `list(reversed(a))` |
| Read numbers from a line | `list(map(int, input().split()))` |
| Letter ↔ number | `ord(c)`, `chr(n)` |
| Binary | `bin(n)[2:]`, back with `int(s, 2)` |
| Smallest / largest by a rule | `min(a, key=...)`, `max(a, key=...)` |
