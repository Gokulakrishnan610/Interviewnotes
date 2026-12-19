# 02 – Data Structures: Internals and Big-O

**1. How is a Python `list` stored?**
As a **dynamic array** of **pointers** to objects. It keeps spare capacity, so `append` is **O(1) amortised**. When it is full, it grows by about 1.125× plus a little, and copies the pointers to a bigger block.

```python
import sys

a = []
sizes = []
for i in range(10):
    a.append(i)
    sizes.append(sys.getsizeof(a))
print(sizes)
```

Output:

```text
[88, 88, 88, 88, 120, 120, 120, 120, 184, 184]
```

The size jumps only sometimes: that is the spare capacity being used up.

**2. Big-O of list operations?**

| Operation | Time |
|---|---|
| `a[i]`, `a[i] = x`, `len(a)`, `append`, `pop()` | O(1) |
| `insert(0, x)`, `pop(0)`, `del a[i]`, `x in a`, `index`, `remove`, `min`, `max` | O(n) |
| slice `a[i:j]` | O(j − i) |
| `sort`, `sorted` | O(n log n) |

**3. Can a list hold different types?** Yes, because it only holds pointers: `[1, "a", 3.5, [2]]`.

**4. List vs tuple?**

| list | tuple |
|---|---|
| Mutable | Immutable |
| `[1, 2]` | `(1, 2)` or `1, 2` |
| Can't be a dict key | Can be a dict key (if its items are hashable) |
| A bit more memory | Less memory, slightly faster to create |
| Same type items, changing data | Fixed records: `(x, y)`, function returning many values |

```python
import sys
print(sys.getsizeof([1, 2, 3]), sys.getsizeof((1, 2, 3)))
```

Output:

```text
88 64
```

**5. How does a `dict` work?** A **hash table**: `hash(key)` picks a slot; collisions are handled by **open addressing** (probing other slots); the table resizes when about 2/3 full. Since Python 3.7 a dict **keeps insertion order** (it stores entries in a compact array plus an index table).

**6. Big-O of dict and set?** Lookup, insert and delete are **O(1) on average**, O(n) in the rare worst case (many collisions). Iterating is O(n).

**7. What can be a dict key or set item?** Only **hashable** objects: their hash never changes, so they are normally immutable (`int`, `str`, `tuple` of hashables, `frozenset`). Lists, dicts and sets can't be keys.

```python
d = {}
try:
    d[[1, 2]] = "x"
except TypeError as e:
    print("TypeError:", e)
d[(1, 2)] = "ok"
print(d)
```

Output:

```text
TypeError: unhashable type: 'list'
{(1, 2): 'ok'}
```

**8. Set vs list for `in`?** `x in set` is O(1); `x in list` is O(n). For 1 lakh look-ups in a 1 lakh list, that is 10¹⁰ steps vs 10⁵.

**9. `set` vs `frozenset`?** `frozenset` is immutable and hashable, so it can be a dict key or live inside another set.

**10. What is a `deque` and why use it?** `collections.deque` is a **doubly linked list of blocks**: `append`, `appendleft`, `pop`, `popleft` are all **O(1)**. Use it for queues and BFS. `list.pop(0)` is O(n). Indexing in the middle is O(n).

**11. `heapq`?** A **binary min-heap** stored in a plain list: `heappush`/`heappop` O(log n), `heap[0]` O(1), `heapify` O(n).

**12. Is a Python `str` mutable? How is it stored?** Immutable, a sequence of Unicode code points. CPython stores each string with 1, 2 or 4 bytes per character, depending on the widest character in it (PEP 393). `len` is O(1).

**13. Why is `s += x` in a loop slow, and what is faster?** Each `+=` may copy the whole string, so a loop is O(n²) in the worst case. Collect parts in a list and `"".join(parts)` once: O(n).

**14. Shallow copy vs deep copy?**
- **Shallow** (`a.copy()`, `list(a)`, `a[:]`, `copy.copy`): a new outer container, the **same** inner objects.
- **Deep** (`copy.deepcopy`): copies everything, recursively.

```python
import copy

a = [[1, 2], [3, 4]]
s = a.copy()
d = copy.deepcopy(a)
a[0].append(99)
print(s, d)
```

Output:

```text
[[1, 2, 99], [3, 4]] [[1, 2], [3, 4]]
```

**15. Why does `[[0] * 3] * 3` cause a bug?** The outer `* 3` copies the **pointer** to the same inner list 3 times.

```python
bad = [[0] * 3] * 3
bad[0][0] = 1
good = [[0] * 3 for _ in range(3)]
good[0][0] = 1
print(bad)
print(good)
```

Output:

```text
[[1, 0, 0], [1, 0, 0], [1, 0, 0]]
[[1, 0, 0], [0, 0, 0], [0, 0, 0]]
```

**16. What algorithm does `sort` use? Is it stable?** **Timsort** (a mix of merge sort and insertion sort that finds runs already in order). O(n log n) worst case, O(n) on nearly sorted data, and **stable** (equal items keep their order). Python 3.11+ uses Powersort for merging, which is in the same family.

**17. `sort()` vs `sorted()`?** `a.sort()` sorts **in place** and returns `None` (lists only). `sorted(x)` takes any iterable and returns a **new** list.

**18. How do you sort by several keys?** Return a tuple from `key`: `sorted(people, key=lambda p: (-p.age, p.name))` sorts by age descending, then name.

**19. How big can an `int` be?** Unlimited (arbitrary precision); it just uses more memory. `2 ** 1000` works. No overflow, unlike Java's `int`.

**20. Why is `0.1 + 0.2 != 0.3`?** Floats are binary fractions (IEEE 754 doubles); 0.1 can't be stored exactly. Compare with `math.isclose(a, b)`, or use `decimal.Decimal` for money and `fractions.Fraction` for exact fractions.

```python
import math
print(0.1 + 0.2, 0.1 + 0.2 == 0.3, math.isclose(0.1 + 0.2, 0.3))
```

Output:

```text
0.30000000000000004 False True
```

**21. What are `array.array` and NumPy arrays?** Lists of pointers waste memory for numbers. `array.array("i", ...)` and NumPy arrays store raw numbers next to each other, using much less memory, and NumPy does maths on the whole array in C.
