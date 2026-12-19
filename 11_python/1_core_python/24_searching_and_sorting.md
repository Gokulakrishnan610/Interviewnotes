# 24 – Searching and Sorting

## Big-O in one table

| Big-O | Name | n = 10⁵ means about | Example |
|---|---|---|---|
| O(1) | constant | 1 step | `a[i]`, dict lookup |
| O(log n) | logarithmic | 17 steps | binary search |
| O(n) | linear | 10⁵ steps | one loop |
| O(n log n) | | 1.7 × 10⁶ | `sorted()`, merge sort |
| O(n²) | quadratic | 10¹⁰: **too slow** | two nested loops |
| O(2ⁿ) | exponential | impossible | all subsets |

Python does roughly **10⁷ simple steps per second**. If n is 10⁵, an O(n²) solution won't finish in time; look for O(n log n) or O(n).

## Sorting in Python: sort() and sorted()

```python
a = [5, 2, 9, 1]
b = sorted(a)                   # new list
a.sort(reverse=True)            # in place, returns None
print(a, b)
words = ["banana", "kiwi", "apple", "fig"]
print(sorted(words, key=len))                     # by length (stable: ties keep order)
print(sorted(words, key=lambda w: (len(w), w)))   # by length, then alphabet
print(sorted(words, key=lambda w: w[-1]))         # by last letter
people = [("anu", 22), ("ravi", 19), ("bala", 22)]
print(sorted(people, key=lambda p: (-p[1], p[0])))  # age high→low, then name
```

Output:

```text
[9, 5, 2, 1] [1, 2, 5, 9]
['fig', 'kiwi', 'apple', 'banana']
['fig', 'kiwi', 'apple', 'banana']
['banana', 'apple', 'fig', 'kiwi']
[('anu', 22), ('bala', 22), ('ravi', 19)]
```

Python uses **Timsort**: O(n log n), **stable** (equal items keep their order), and very fast on data that is already partly sorted.

### Custom comparison: cmp_to_key
When the rule compares **two items to each other**, write a compare function returning negative (a first), positive (b first) or 0.

```python
from functools import cmp_to_key

def compare(a, b):           # largest number formed by joining
    if a + b > b + a:
        return -1
    if a + b < b + a:
        return 1
    return 0

nums = ["3", "30", "34", "5", "9"]
print("".join(sorted(nums, key=cmp_to_key(compare))))
```

Output:

```text
9534330
```

## Linear and binary search

```python
def linear(a, x):
    for i in range(len(a)):
        if a[i] == x:
            return i
    return -1

def binary(a, x):                  # a must be sorted
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] == x:
            return mid
        if a[mid] < x:
            lo = mid + 1           # x is on the right
        else:
            hi = mid - 1           # x is on the left
    return -1

a = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
print(linear(a, 23), binary(a, 23), binary(a, 7))
```

Output:

```text
5 5 -1
```

```steps
2 5 8 12 16 23 38 56 72 91 :: lo=0 mid=4 hi=9 :: `a[4]` = 16 < 23 → search the right half: lo = 5
2 5 8 12 16 23 38 56 72 91 :: lo=5 mid=7 hi=9 :: `a[7]` = 56 > 23 → search the left half: hi = 6 :: dim=0..4
2 5 8 12 16 23 38 56 72 91 :: lo=5 mid=5 hi=6 :: `a[5]` = 23: **found at 5** in 3 steps :: g=5 dim=0..4,7..9
```

More binary search patterns are on the [binary search page](../2_dsa_patterns/06_binary_search.md). The `bisect` module does it for you (see [page 22](22_collections_and_useful_modules.md)).

## The five sorts you should be able to write

### Bubble sort: swap neighbours, the biggest bubbles to the end

```python
def bubble(a):
    a = a[:]
    n = len(a)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):          # the last i items are already in place
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:                     # no swaps: already sorted
            break
    return a

print(bubble([5, 1, 4, 2, 8]))
```

Output:

```text
[1, 2, 4, 5, 8]
```

### Selection sort: pick the smallest, put it in front

```python
def selection(a):
    a = a[:]
    for i in range(len(a)):
        m = i
        for j in range(i + 1, len(a)):
            if a[j] < a[m]:
                m = j
        a[i], a[m] = a[m], a[i]
    return a

print(selection([64, 25, 12, 22, 11]))
```

Output:

```text
[11, 12, 22, 25, 64]
```

### Insertion sort: insert each item into the sorted part on its left

```python
def insertion(a):
    a = a[:]
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:       # shift bigger items right
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a

print(insertion([12, 11, 13, 5, 6]))
```

Output:

```text
[5, 6, 11, 12, 13]
```

### Merge sort: split in half, sort each half, merge

```python
def merge_sort(a):
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    left, right = merge_sort(a[:mid]), merge_sort(a[mid:])
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    return out + left[i:] + right[j:]

print(merge_sort([38, 27, 43, 3, 9, 82, 10]))
```

Output:

```text
[3, 9, 10, 27, 38, 43, 82]
```

### Quick sort: pick a pivot, smaller left, bigger right

```python
def quick(a):
    if len(a) <= 1:
        return a
    pivot = a[len(a) // 2]
    return quick([x for x in a if x < pivot]) + [x for x in a if x == pivot] + quick([x for x in a if x > pivot])

print(quick([10, 7, 8, 9, 1, 5]))
```

Output:

```text
[1, 5, 7, 8, 9, 10]
```

### Counting sort: for small integer ranges, O(n + k)

```python
a = [4, 2, 2, 8, 3, 3, 1]
count = [0] * (max(a) + 1)
for x in a:
    count[x] += 1
out = []
for value in range(len(count)):
    out += [value] * count[value]
print(out)
```

Output:

```text
[1, 2, 2, 3, 3, 4, 8]
```

## Comparison

| Sort | Best | Average | Worst | Extra space | Stable |
|---|---|---|---|---|---|
| Bubble | O(n) | O(n²) | O(n²) | O(1) | Yes |
| Selection | O(n²) | O(n²) | O(n²) | O(1) | No |
| Insertion | O(n) | O(n²) | O(n²) | O(1) | Yes |
| Merge | O(n log n) | O(n log n) | O(n log n) | O(n) | Yes |
| Quick | O(n log n) | O(n log n) | O(n²) | O(log n) | No |
| Counting | O(n + k) | O(n + k) | O(n + k) | O(k) | Yes |
| Python `sorted` (Timsort) | O(n) | O(n log n) | O(n log n) | O(n) | Yes |

**In a coding round, use `sorted()`** unless the question asks you to implement a sort.

## Try yourself
1. Sort a list of strings by the number of vowels, then alphabetically.
2. Sort 0s, 1s and 2s in one pass (see [two pointers](../2_dsa_patterns/02_two_pointers.md)).
3. Find the k-th smallest element with sorting, then with `heapq`.
