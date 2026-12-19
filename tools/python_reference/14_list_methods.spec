@out 11_python/1_core_python/14_list_methods.md
# 14 – List: Every Function and Operation

The previous page explained **how lists work**. This page lists **every list method and operation**, what it does, when to use it, an example, and the real result. Each table row starts again from the setup shown above the table, so rows don't affect each other.

**Result column:** `a = [...]` means the example **changed** `a` (and returned nothing). `returns X, a = [...]` means it returned X **and** changed `a`. A plain value means it only returned that value and `a` is unchanged.

## The 11 list methods at a glance

| Method | Changes the list? | Returns | Time |
|---|---|---|---|
| `append(x)` | Yes | None | O(1) |
| `extend(iterable)` | Yes | None | O(k) |
| `insert(i, x)` | Yes | None | O(n) |
| `remove(x)` | Yes | None | O(n) |
| `pop()` / `pop(i)` | Yes | The removed item | O(1) / O(n) |
| `clear()` | Yes | None | O(n) |
| `index(x)` | No | First position of x | O(n) |
| `count(x)` | No | How many times x appears | O(n) |
| `sort()` | Yes | None | O(n log n) |
| `reverse()` | Yes | None | O(n) |
| `copy()` | No | A shallow copy | O(n) |

**Biggest trap:** methods that change the list return `None`. `a = a.sort()` makes `a` become `None`.

## 1. Adding items

@setup a = [3, 1, 2]
|> append(x) | Add one item at the end. The most used method: build a list in a loop | a.append(5)
|> append(list) | Adds the whole list as **one** item (a nested list) | a.append([7, 8])
|> extend(iterable) | Add **each** item of another list at the end | a.extend([7, 8])
|> extend(string) | A string is iterable, so each character is added | a.extend("hi")
|> insert(i, x) | Put x **before** position i; later items shift right | a.insert(1, 99)
|> insert(0, x) | Add at the front (slow for big lists: use deque) | a.insert(0, 99)
|> insert(big, x) | An index past the end just appends | a.insert(100, 99)
|> + | New list joining two lists; `a` is unchanged | a + [7, 8]
|> += | Same as extend: changes `a` | a += [7, 8]
|> * | Repeat a list | a * 2
|> [0] * n | A list of n zeros. Use it for counters and dp arrays | [0] * 5

## 2. Removing items

@setup a = [5, 3, 8, 3, 1]
|> remove(x) | Remove the **first** x (by value) | a.remove(3)
|> remove(missing) | Error if the value is not there: check `if x in a` first | a.remove(42)
|> pop() | Remove and return the **last** item. Use the list as a stack | a.pop()
|> pop(i) | Remove and return the item at index i | a.pop(1)
|> pop(0) | Remove the first item (O(n): use deque.popleft for queues) | a.pop(0)
|> pop() on empty | Error on an empty list | [].pop()
|> del a[i] | Delete by index, returns nothing | del a[0]
|> del a[i:j] | Delete a slice | del a[1:3]
|> clear() | Remove everything | a.clear()
|> a[:] = [] | Same as clear | a[:] = []
|> remove all of x | Build a new list without x | [x for x in a if x != 3]

## 3. Finding things

@setup a = [5, 3, 8, 3, 1]
|> x in a | Is x in the list? True or False | 8 in a
|> x not in a | The opposite | 8 not in a
|> index(x) | Position of the **first** x | a.index(3)
|> index(x, start) | Search from start onwards: finds the next one | a.index(3, 2)
|> index(missing) | Error if not found | a.index(42)
|> count(x) | How many times x appears | a.count(3)
|> len(a) | Number of items | len(a)
|> min(a), max(a) | Smallest and largest | (min(a), max(a))
|> sum(a) | Total | sum(a)
|> a.index(max(a)) | Position of the largest | a.index(max(a))
|> all positions of x | enumerate with a condition | [i for i, x in enumerate(a) if x == 3]

## 4. Indexing and slicing

Indexes: `a[0]` is the first, `a[-1]` the last. A slice `a[start:stop:step]` gives a **new list** from `start` up to but **not including** `stop`.

@setup a = [10, 20, 30, 40, 50]
|> a[i] | Item at index i | a[2]
|> a[-1] | Last item | a[-1]
|> a[-2] | Second last | a[-2]
|> a[out of range] | Error | a[5]
|> a[i] = x | Replace an item | a[0] = 99
|> a[start:stop] | Items start ... stop − 1 | a[1:4]
|> a[:k] | First k items | a[:2]
|> a[k:] | Everything from index k | a[2:]
|> a[-k:] | Last k items | a[-2:]
|> a[::2] | Every second item | a[::2]
|> a[::-1] | Reversed copy | a[::-1]
|> a[:] | Shallow copy of the whole list | a[:]
|> slice out of range | Slices never raise errors | a[3:100]
|> a[i:j] = list | Replace a slice (can change the length) | a[1:3] = [7]
|> a[i:i] = list | Insert many items at i | a[1:1] = [1, 2]

## 5. Sorting and reversing

@setup a = [3, 1, 2]
@setup words = ["banana", "Apple", "fig"]
|> sort() | Sorts **in place**, returns None | a.sort()
|> sort(reverse=True) | Descending | a.sort(reverse=True)
|> sorted(a) | **New** sorted list; a is unchanged | sorted(a)
|> sort(key=len) | Sort by length | words.sort(key=len)
|> sort(key=str.lower) | Ignore case (capitals normally come first) | words.sort(key=str.lower)
|> sort() default | Upper case sorts before lower case | sorted(words)
|> sort(key=lambda) | Sort by the last letter | words.sort(key=lambda w: w[-1])
|> a = a.sort() | The classic bug: sort returns None | a = a.sort()
|> reverse() | Reverses in place | a.reverse()
|> a[::-1] | Reversed copy, a unchanged | a[::-1]

@setup pairs = [("ravi", 82), ("anu", 95), ("bala", 82)]
|> sort by a field | Sort tuples by the 2nd value | sorted(pairs, key=lambda p: p[1])
|> descending + tie-break | Marks high to low, then name A to Z | sorted(pairs, key=lambda p: (-p[1], p[0]))
|> stable sort | Equal keys keep their original order (ravi stays before bala) | sorted(pairs, key=lambda p: p[1], reverse=True)

## 6. Copying

@setup a = [1, [2, 3]]
|> b = a | **Not a copy**: both names point to the same list | b = a; b.append(9)
|> copy() | Shallow copy: a new outer list | b = a.copy(); b.append(9)
|> shallow trap | The inner list is still shared | b = a.copy(); b[1].append(9)
|> deepcopy | Copies inner lists too | import copy; b = copy.deepcopy(a); b[1].append(9)
|> list(a), a[:] | Other ways to make a shallow copy | list(a) == a[:] == a.copy()

## 7. Building lists: comprehensions

`[expression for item in iterable if condition]` builds a new list in one line.

|> squares | Apply a formula to each item | [x * x for x in range(1, 6)]
|> with a filter | Keep only some items | [x for x in range(10) if x % 3 == 0]
|> if / else | Choose a value per item (the if goes before the for) | ["even" if x % 2 == 0 else "odd" for x in range(4)]
|> from a string | Characters that are digits | [c for c in "a1b2c3" if c.isdigit()]
|> nested | All pairs (i, j) with i < j | [(i, j) for i in range(3) for j in range(i + 1, 3)]
|> 2D grid | 3 rows × 4 columns of zeros, each row separate | [[0] * 4 for _ in range(3)]
|> flatten | 2D list → 1D | [x for row in [[1, 2], [3, 4]] for x in row]

## 8. Unpacking

|> a, b = list | Take items into variables | a, b = [1, 2]
|> first, *rest | * collects the remaining items | first, *rest = [1, 2, 3, 4]
|> *init, last | Last item and everything before it | *init, last = [1, 2, 3, 4]
|> swap | Swap two items in a list | a = [1, 2, 3]; a[0], a[2] = a[2], a[0]

## 9. Comparing lists

|> == | Same items in the same order | [1, 2] == [1, 2]
|> order matters | Different order means not equal | [1, 2] == [2, 1]
|> < | Compares item by item, like a dictionary | [1, 2, 9] < [1, 3]
|> is | Same object, not just equal | [1] is [1]

## 10. Other useful things

|> joining strings | Join a list of strings into one | "-".join(["a", "b", "c"])
|> joining numbers | Convert to str first | " ".join(map(str, [1, 2, 3]))
|> remove duplicates | set loses order; dict.fromkeys keeps it | list(dict.fromkeys([3, 1, 3, 2, 1]))
|> frequency | Count each value (see page 22, Counter) | {x: [1, 2, 2, 3].count(x) for x in set([1, 2, 2, 3])}
|> the [[0]*m]*n trap | All rows are the **same** list | g = [[0] * 2] * 3; g[0][0] = 1
|> enumerate | Index and value together | [f"{i}:{x}" for i, x in enumerate(["a", "b"])]
|> zip | Two lists side by side | [x + y for x, y in zip([1, 2], [10, 20])]
|> rotate left by k | Slicing | (lambda a, k: a[k:] + a[:k])([1, 2, 3, 4, 5], 2)
|> rotate right by k | Slicing | (lambda a, k: a[-k:] + a[:-k])([1, 2, 3, 4, 5], 2)
|> max with index | Position of the largest | max(range(4), key=[5, 9, 2, 9].__getitem__)
|> sum of 2D list | Sum every row, then add | sum(sum(r) for r in [[1, 2], [3, 4]])
