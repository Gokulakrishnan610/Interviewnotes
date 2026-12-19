# 20 – Tuples and Sets (with every method)

## Tuple: a list that can't change

A **tuple** is an ordered collection like a list, written with round brackets: `t = (10, 20, 30)`. Once made, it **can't be changed** (immutable).

**Why use a tuple?**
- To return **several values** from a function: `return mn, mx`.
- As a **dict key or set item** (lists can't be, because they can change).
- For fixed records like a point `(x, y)` or `(name, marks)`.
- Slightly faster and smaller than a list.

Each row starts from:

```python
t = (10, 20, 30, 20)
```

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `t[i]` | Index like a list | `t[1]` | `20` |
| `t[a:b]` | Slicing gives a new tuple | `t[1:3]` | `(20, 30)` |
| `t[i] = x` | Can't change a tuple | `t[0] = 5` | `raises TypeError: 'tuple' object does not support item assignment` |
| `count(x)` | How many times x appears (method 1 of 2) | `t.count(20)` | `2` |
| `index(x)` | First position of x (method 2 of 2) | `t.index(20)` | `1` |
| `len, min, max, sum` | Built-ins work the same as on lists | `(len(t), min(t), max(t), sum(t))` | `(4, 10, 30, 80)` |
| `x in t` | Membership | `30 in t` | `True` |
| `+ and *` | Make new tuples | `t + (40,) + (0,) * 2` | `(10, 20, 30, 20, 40, 0, 0)` |
| `one-item tuple` | Needs a trailing comma: (5) is just the number 5 | `[type((5)).__name__, type((5,)).__name__]` | `['int', 'tuple']` |
| `packing` | Commas make a tuple, brackets are optional | `p = 3, 4` | `p = (3, 4)` |
| `unpacking` | Take items into variables | `a, b, c, d = t` | `a = 10, b = 20, c = 30, d = 20` |
| `swap` | a, b = b, a works by packing then unpacking | `a, b = 1, 2; a, b = b, a` | `a = 2, b = 1` |
| `tuple → list` | To change it, convert, change, convert back | `lst = list(t); lst[0] = 99; t2 = tuple(lst)` | `lst = [99, 20, 30, 20], t2 = (99, 20, 30, 20)` |
| `sorted(t)` | Returns a **list** | `sorted(t)` | `[10, 20, 20, 30]` |
| `as a dict key` | Tuples can be keys; lists can't | `{(0, 0): "origin"}[(0, 0)]` | `'origin'` |
| `compare` | Item by item: used for sorting by several keys | `(1, "b") < (1, "c")` | `True` |
| `mutable inside` | A list inside a tuple can still change | `m = ([1], 2); m[0].append(9)` | `m = ([1, 9], 2)` |


## Set: unique items, fast lookup

A **set** keeps only **unique** items, with **no order** and no indexes. Checking `x in s` takes O(1) on average (a list takes O(n)), because sets are built on a **hash table**.

**When to use a set:**
- Remove duplicates.
- "Have I seen this before?" checks in a loop.
- Common or different items between two groups (intersection, difference).

```mermaid
flowchart LR
    A["a = {1, 2, 3, 4}"] --> U["a | b = {1, 2, 3, 4, 5, 6}  union"]
    B["b = {3, 4, 5, 6}"] --> U
    A --> I["a & b = {3, 4}  intersection"]
    B --> I
    A --> D["a - b = {1, 2}  difference"]
    A --> X["a ^ b = {1, 2, 5, 6}  symmetric difference"]
```

## 1. Creating a set

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `{1, 2, 3}` | A set literal | `{3, 1, 2, 3}` | `{1, 2, 3}` |
| `set()` | An **empty set**. {} is an empty **dict**, not a set! | `[type(set()).__name__, type({}).__name__]` | `['set', 'dict']` |
| `set(list)` | Remove duplicates from a list | `set([1, 2, 2, 3, 3, 3])` | `{1, 2, 3}` |
| `set(string)` | Unique characters | `sorted(set("banana"))` | `['a', 'b', 'n']` |
| `len(set(x))` | Count distinct values | `len(set([5, 5, 6, 7, 7]))` | `3` |
| `set comprehension` | Build with a rule | `{x % 3 for x in range(10)}` | `{0, 1, 2}` |
| `unhashable items` | Lists can't go into a set; tuples can | `{[1, 2]}` | `raises TypeError: unhashable type: 'list'` |
| `frozenset` | An immutable set (can be a dict key or inside a set) | `frozenset([1, 2]) \| {3}` | `frozenset({1, 2, 3})` |


## 2. Adding and removing

Each row starts from:

```python
s = {1, 2, 3}
```

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `add(x)` | Add one item (nothing happens if it's already there) | `s.add(4)` | `s = {1, 2, 3, 4}` |
| `add(existing)` | Duplicates are ignored | `s.add(2)` | `None (nothing changed)` |
| `update(iterable)` | Add many items | `s.update([3, 4, 5])` | `s = {1, 2, 3, 4, 5}` |
| `remove(x)` | Remove x; **error** if missing | `s.remove(2)` | `s = {1, 3}` |
| `remove(missing)` | KeyError | `s.remove(9)` | `raises KeyError: 9` |
| `discard(x)` | Remove x; **no error** if missing (safer) | `s.discard(9)` | `None (nothing changed)` |
| `pop()` | Remove and return **some** item (which one is not defined) | `s.pop()` | `returns 1, s = {2, 3}` |
| `clear()` | Remove everything | `s.clear()` | `s = set()` |
| `copy()` | Shallow copy | `c = s.copy(); c.add(9)` | `c = {1, 2, 3, 9}` |


## 3. Checking

Each row starts from:

```python
s = {1, 2, 3}
```

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `x in s` | Membership in O(1) | `2 in s` | `True` |
| `issubset(t) / <=` | Every item of s is in t | `s.issubset({1, 2, 3, 4})` | `True` |
| `issuperset(t) / >=` | s contains every item of t | `s >= {1, 2}` | `True` |
| `<` | Proper subset (smaller and inside) | `{1, 2} < s` | `True` |
| `isdisjoint(t)` | No common items | `s.isdisjoint({7, 8})` | `True` |
| `==` | Same items (order doesn't matter) | `{1, 2, 3} == {3, 2, 1}` | `True` |


## 4. Set algebra (each returns a new set)

Each row starts from:

```python
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
```

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `union / \|` | Items in either | `a \| b` | `{1, 2, 3, 4, 5, 6}` |
| `union(...)` | Method form takes any iterable | `a.union([9])` | `{1, 2, 3, 4, 9}` |
| `intersection / &` | Items in both. Use it for "common elements" | `a & b` | `{3, 4}` |
| `difference / -` | In a, not in b | `a - b` | `{1, 2}` |
| `symmetric_difference / ^` | In exactly one of them | `a ^ b` | `{1, 2, 5, 6}` |
| `intersection_update / &=` | Keep only common items, changes a | `a &= b` | `a = {3, 4}` |
| `difference_update / -=` | Remove b's items from a | `a -= b` | `a = {1, 2}` |
| `symmetric_difference_update / ^=` | Changes a | `a ^= b` | `a = {1, 2, 5, 6}` |
| `update / \|=` | Add b's items to a | `a \|= b` | `a = {1, 2, 3, 4, 5, 6}` |


## 5. Useful patterns

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `duplicates in a list` | Values that appear more than once | `sorted({x for x in [4, 1, 4, 2, 1] if [4, 1, 4, 2, 1].count(x) > 1})` | `[1, 4]` |
| `common elements of two lists` | Intersection, then sort | `sorted(set([1, 2, 3, 4]) & set([2, 4, 6]))` | `[2, 4]` |
| `unique while keeping order` | dict.fromkeys | `list(dict.fromkeys([3, 1, 3, 2]))` | `[3, 1, 2]` |
| `all unique?` | Length of the set equals the length of the list | `len(set("abc")) == len("abc")` | `True` |
| `missing number 1..n` | Set difference | `sorted(set(range(1, 6)) - {1, 2, 4})` | `[3, 5]` |
| `pangram` | Contains every letter | `set("abcdefghijklmnopqrstuvwxyz") <= set("the quick brown fox jumps over the lazy dog")` | `True` |


**"Seen before" with a set**, the pattern behind many problems:

```python
a = list(map(int, input().split()))
seen = set()
for x in a:
    if x in seen:            # O(1) check
        print("first repeated:", x)
        break
    seen.add(x)
else:                        # runs only if the loop did not break
    print("no repeats")
```

Input:

```input
3 5 1 5 3
```

Output:

```text
first repeated: 5
```
