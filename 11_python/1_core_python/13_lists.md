# 13 – Lists: How They Work

A **list** is Python's array: an **ordered, changeable** collection that can grow and shrink, and can hold any mix of types. It is the data structure you will use in almost every problem. The next page, [List: every function](14_list_methods.md), lists every method; this page explains how lists behave.

## Indexes: positive and negative
Every item has two indexes: counting from the front (`0, 1, 2, ...`) and from the back (`-1, -2, ...`).

```steps
10 20 30 40 50 :: a[0]=0 a[1]=1 a[-1]=4 a[-2]=3 :: Positive indexes start at 0 from the left. Negative ones start at -1 from the right: `a[-1]` is always the last item.
```

```python
a = [10, 20, 30, 40, 50]
print(a[0], a[-1], a[len(a) - 1], a[-2])
a[1] = 25                     # lists can be changed
print(a, len(a))
```

Output:

```text
10 50 50 40
[10, 25, 30, 40, 50] 5
```

## Slicing: `a[start:stop:step]`
A slice is a **new list** from `start` up to but **not including** `stop`. Missing `start` means "from the beginning", missing `stop` means "to the end".

```steps
10 20 30 40 50 60 :: start=1 stop=4 :: `a[1:4]` takes indexes 1, 2, 3 (stop is not included) → `[20, 30, 40]` :: win=1..3
10 20 30 40 50 60 :: :: `a[::2]` takes every second item → `[10, 30, 50]` :: g=0,2,4
10 20 30 40 50 60 :: :: `a[-3:]` takes the last three → `[40, 50, 60]` :: o=3..5
```

```python
a = [10, 20, 30, 40, 50, 60]
print(a[1:4], a[:2], a[3:], a[-3:])
print(a[::2], a[1::2], a[::-1])
print(a[4:100], a[10:])        # slices never give index errors
b = a[:]                       # a copy
b[0] = 0
print(a[0], b[0])
```

Output:

```text
[20, 30, 40] [10, 20] [40, 50, 60] [40, 50, 60]
[10, 30, 50] [20, 40, 60] [60, 50, 40, 30, 20, 10]
[50, 60] []
10 0
```

## How a list is stored
A Python list is a **dynamic array of references**: a block of memory holding pointers to the item objects. When it fills up, Python allocates a bigger block (about 12% extra) and copies the pointers.

| Operation | Time | Why |
|---|---|---|
| `a[i]`, `a[i] = x` | O(1) | Jump straight to slot i |
| `append(x)`, `pop()` | O(1) amortised | Work at the end, no shifting |
| `insert(0, x)`, `pop(0)` | O(n) | Every item shifts by one |
| `x in a`, `index(x)`, `remove(x)` | O(n) | Checks items one by one |
| `sort()` | O(n log n) | Timsort |
| `a[i:j]` | O(j − i) | Copies the slice |

So: **use the end of a list** as a stack; use `collections.deque` for a queue; use a **set** for fast `in`.

## Names point to lists: copying matters

```mermaid
flowchart LR
    a["a"] --> L["list object [1, 2, 3]"]
    b["b = a"] --> L
    c["c = a.copy()"] --> L2["another list [1, 2, 3]"]
```

```python
a = [1, 2, 3]
b = a            # same list, two names
c = a.copy()     # a new list
a.append(4)
print(a, b, c)
print(a is b, a is c, a == c[:3] + [4])
```

Output:

```text
[1, 2, 3, 4] [1, 2, 3, 4] [1, 2, 3]
True False True
```

### Shallow vs deep copy
`copy()`, `a[:]` and `list(a)` copy only the **outer** list. Inner lists are still shared. Use `copy.deepcopy` for nested lists.

```python
import copy

grid = [[1, 2], [3, 4]]
shallow = grid.copy()
deep = copy.deepcopy(grid)
grid[0][0] = 99
print(shallow[0][0], deep[0][0])
```

Output:

```text
99 1
```

## Building lists

```python
a = []                              # empty, then append in a loop
for i in range(5):
    a.append(i * i)
print(a)
print([i * i for i in range(5)])    # the same, as a comprehension
print([0] * 5, list(range(3)), list("hey"))
print([x for x in range(20) if x % 3 == 0])
print([[r * 3 + c for c in range(3)] for r in range(2)])   # 2D
```

Output:

```text
[0, 1, 4, 9, 16]
[0, 1, 4, 9, 16]
[0, 0, 0, 0, 0] [0, 1, 2] ['h', 'e', 'y']
[0, 3, 6, 9, 12, 15, 18]
[[0, 1, 2], [3, 4, 5]]
```

## The 2D list trap

```python
bad = [[0] * 3] * 2           # two references to ONE row
bad[0][0] = 1
good = [[0] * 3 for _ in range(2)]
good[0][0] = 1
print(bad)
print(good)
```

Output:

```text
[[1, 0, 0], [1, 0, 0]]
[[1, 0, 0], [0, 0, 0]]
```

Always build 2D lists with a comprehension.

## Looping and changing safely

```python
a = [1, 2, 2, 3, 2]
for x in a:                   # WRONG: removing while looping skips items
    if x == 2:
        a.remove(x)
print(a)
a = [1, 2, 2, 3, 2]
a = [x for x in a if x != 2]  # RIGHT: build a new list
print(a)
```

Output:

```text
[1, 3, 2]
[1, 3]
```

## Lists vs other collections

| Need | Use |
|---|---|
| Ordered items, change them, duplicates allowed | `list` |
| Fixed record, dict key, return several values | `tuple` |
| Unique items, fast `in` | `set` |
| Look up by key | `dict` |
| Add/remove at both ends fast | `collections.deque` |
| Numbers only, memory-tight | `array.array` (rare in interviews) |

## Try yourself
1. Without `reverse()` or slicing, reverse a list in place with two indexes.
2. Rotate a list right by k with slicing.
3. Make a 3 × 3 grid of zeros and set the diagonal to 1.

Next: **[List: every function](14_list_methods.md)**.
