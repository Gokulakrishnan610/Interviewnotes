@out 11_python/1_core_python/20_tuples_and_sets.md
# 20 – Tuples and Sets (with every method)

## Tuple: a list that can't change

A **tuple** is an ordered collection like a list, written with round brackets: `t = (10, 20, 30)`. Once made, it **can't be changed** (immutable).

**Why use a tuple?**
- To return **several values** from a function: `return mn, mx`.
- As a **dict key or set item** (lists can't be, because they can change).
- For fixed records like a point `(x, y)` or `(name, marks)`.
- Slightly faster and smaller than a list.

@setup t = (10, 20, 30, 20)
|> t[i] | Index like a list | t[1]
|> t[a:b] | Slicing gives a new tuple | t[1:3]
|> t[i] = x | Can't change a tuple | t[0] = 5
|> count(x) | How many times x appears (method 1 of 2) | t.count(20)
|> index(x) | First position of x (method 2 of 2) | t.index(20)
|> len, min, max, sum | Built-ins work the same as on lists | (len(t), min(t), max(t), sum(t))
|> x in t | Membership | 30 in t
|> + and * | Make new tuples | t + (40,) + (0,) * 2
|> one-item tuple | Needs a trailing comma: (5) is just the number 5 | [type((5)).__name__, type((5,)).__name__]
|> packing | Commas make a tuple, brackets are optional | p = 3, 4
|> unpacking | Take items into variables | a, b, c, d = t
|> swap | a, b = b, a works by packing then unpacking | a, b = 1, 2; a, b = b, a
|> tuple → list | To change it, convert, change, convert back | lst = list(t); lst[0] = 99; t2 = tuple(lst)
|> sorted(t) | Returns a **list** | sorted(t)
|> as a dict key | Tuples can be keys; lists can't | {(0, 0): "origin"}[(0, 0)]
|> compare | Item by item: used for sorting by several keys | (1, "b") < (1, "c")
|> mutable inside | A list inside a tuple can still change | m = ([1], 2); m[0].append(9)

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

|> {1, 2, 3} | A set literal | {3, 1, 2, 3}
|> set() | An **empty set**. {} is an empty **dict**, not a set! | [type(set()).__name__, type({}).__name__]
|> set(list) | Remove duplicates from a list | set([1, 2, 2, 3, 3, 3])
|> set(string) | Unique characters | sorted(set("banana"))
|> len(set(x)) | Count distinct values | len(set([5, 5, 6, 7, 7]))
|> set comprehension | Build with a rule | {x % 3 for x in range(10)}
|> unhashable items | Lists can't go into a set; tuples can | {[1, 2]}
|> frozenset | An immutable set (can be a dict key or inside a set) | frozenset([1, 2]) | {3}

## 2. Adding and removing

@setup s = {1, 2, 3}
|> add(x) | Add one item (nothing happens if it's already there) | s.add(4)
|> add(existing) | Duplicates are ignored | s.add(2)
|> update(iterable) | Add many items | s.update([3, 4, 5])
|> remove(x) | Remove x; **error** if missing | s.remove(2)
|> remove(missing) | KeyError | s.remove(9)
|> discard(x) | Remove x; **no error** if missing (safer) | s.discard(9)
|> pop() | Remove and return **some** item (which one is not defined) | s.pop()
|> clear() | Remove everything | s.clear()
|> copy() | Shallow copy | c = s.copy(); c.add(9)

## 3. Checking

@setup s = {1, 2, 3}
|> x in s | Membership in O(1) | 2 in s
|> issubset(t) / <= | Every item of s is in t | s.issubset({1, 2, 3, 4})
|> issuperset(t) / >= | s contains every item of t | s >= {1, 2}
|> < | Proper subset (smaller and inside) | {1, 2} < s
|> isdisjoint(t) | No common items | s.isdisjoint({7, 8})
|> == | Same items (order doesn't matter) | {1, 2, 3} == {3, 2, 1}

## 4. Set algebra (each returns a new set)

@setup a = {1, 2, 3, 4}
@setup b = {3, 4, 5, 6}
|> union / \| | Items in either | a | b
|> union(...) | Method form takes any iterable | a.union([9])
|> intersection / & | Items in both. Use it for "common elements" | a & b
|> difference / - | In a, not in b | a - b
|> symmetric_difference / ^ | In exactly one of them | a ^ b
|> intersection_update / &= | Keep only common items, changes a | a &= b
|> difference_update / -= | Remove b's items from a | a -= b
|> symmetric_difference_update / ^= | Changes a | a ^= b
|> update / \|= | Add b's items to a | a |= b

## 5. Useful patterns

|> duplicates in a list | Values that appear more than once | sorted({x for x in [4, 1, 4, 2, 1] if [4, 1, 4, 2, 1].count(x) > 1})
|> common elements of two lists | Intersection, then sort | sorted(set([1, 2, 3, 4]) & set([2, 4, 6]))
|> unique while keeping order | dict.fromkeys | list(dict.fromkeys([3, 1, 3, 2]))
|> all unique? | Length of the set equals the length of the list | len(set("abc")) == len("abc")
|> missing number 1..n | Set difference | sorted(set(range(1, 6)) - {1, 2, 4})
|> pangram | Contains every letter | set("abcdefghijklmnopqrstuvwxyz") <= set("the quick brown fox jumps over the lazy dog")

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
