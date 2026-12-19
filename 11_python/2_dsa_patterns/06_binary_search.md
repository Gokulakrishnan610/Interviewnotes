# 06 – Binary Search Patterns

**Idea:** if the data is sorted, or the answer has a **"no, no, no, yes, yes, yes"** shape, look at the middle and throw half away each step. O(n) becomes O(log n): 1,000,000 items need only 20 steps.

```python
lo, hi = 0, len(a) - 1
while lo <= hi:
    mid = (lo + hi) // 2        # Python ints never overflow, so no (lo + (hi - lo) // 2) needed
    if a[mid] == target: ...
    elif a[mid] < target: lo = mid + 1
    else: hi = mid - 1
```

Python's `bisect` module has binary search built in: `bisect_left(a, x)` = first index where `a[i] >= x`, `bisect_right(a, x)` = first index where `a[i] > x`.

## Problem 1: first and last position of a value

**How it works, step by step**

`a = [5, 7, 7, 8, 8, 8, 10]`, target 8. Two searches: after a hit, one keeps going left and the other keeps going right:

Faded boxes are outside the range still being searched.

```steps
5 7 7 8 8 8 10 :: l=0 mid=3 r=6 :: **First 8:** `a[mid]` = 8: save 3, keep looking left. :: g=3
5 7 7 8 8 8 10 :: l=0 mid=1 r=2 :: **First 8:** `a[mid]` = 7 < 8: go right. :: dim=3,4,5,6
5 7 7 8 8 8 10 :: l=2 mid=2 r=2 :: **First 8:** `a[mid]` = 7 < 8: go right. :: dim=0,1,3,4,5,6
5 7 7 8 8 8 10 :: l=3 r=2 :: **First 8:** l > r, stop. Answer 3. :: g=3 dim=0,1,2,4,5,6
5 7 7 8 8 8 10 :: l=0 mid=3 r=6 :: **Last 8:** `a[mid]` = 8: save 3, keep looking right. :: g=3
5 7 7 8 8 8 10 :: l=4 mid=5 r=6 :: **Last 8:** `a[mid]` = 8: save 5, keep looking right. :: g=5 dim=0,1,2,3
5 7 7 8 8 8 10 :: l=6 mid=6 r=6 :: **Last 8:** `a[mid]` = 10 > 8: go left. :: dim=0,1,2,3,4,5
5 7 7 8 8 8 10 :: l=6 r=5 :: **Last 8:** l > r, stop. Answer 5. :: g=5 dim=0,1,2,3,4,6
```

```python
def search(a, target, first):
    lo, hi, ans = 0, len(a) - 1, -1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] == target:
            ans = mid
            if first:
                hi = mid - 1        # keep looking left
            else:
                lo = mid + 1        # keep looking right
        elif a[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return ans

a = list(map(int, input().split()))
t = int(input())
print(search(a, t, True), search(a, t, False))

import bisect
l = bisect.bisect_left(a, t)
r = bisect.bisect_right(a, t) - 1
print(l, r)
```

Input:

```input
5 7 7 8 8 8 10
8
```

Output:

```text
3 5
3 5
```

## Problem 2: search in a rotated sorted list
After rotation, **one half is always sorted**. Check whether the target lies in that sorted half; if not, it's in the other half.

**How it works, step by step**

`a = [4, 5, 6, 7, 0, 1, 2]`:

Shaded = the sorted half. Faded = already thrown away.

```steps
4 5 6 7 0 1 2 :: l=0 mid=3 r=6 :: **Target 0:** left half 4..7 is sorted. 0 is not in it → search right. :: win=0..3
4 5 6 7 0 1 2 :: l=4 mid=5 r=6 :: **Target 0:** left half 0..1 is sorted. 0 is in it → search left. :: win=4..5 dim=0,1,2,3
4 5 6 7 0 1 2 :: l=4 mid=4 r=4 :: **Target 0:** `a[mid]` = 0, found at 4. :: g=4 dim=0,1,2,3,5,6
4 5 6 7 0 1 2 :: l=0 mid=3 r=6 :: **Target 3:** left half 4..7 is sorted. 3 is not in it → search right. :: win=0..3
4 5 6 7 0 1 2 :: l=4 mid=5 r=6 :: **Target 3:** left half 0..1 is sorted. 3 is not in it → search right. :: win=4..5 dim=0,1,2,3
4 5 6 7 0 1 2 :: l=6 mid=6 r=6 :: **Target 3:** left half 2..2 is sorted. 3 is not in it → search right. :: win=6..6 dim=0,1,2,3,4,5
4 5 6 7 0 1 2 :: l=7 r=6 :: **Target 3:** l > r: not found, −1. :: dim=0..6
```

```python
def search(a, t):
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] == t:
            return mid
        if a[lo] <= a[mid]:                 # left half is sorted
            if a[lo] <= t < a[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:                               # right half is sorted
            if a[mid] < t <= a[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    return -1

a = list(map(int, input().split()))
print(search(a, 0), search(a, 3))
```

Input:

```input
4 5 6 7 0 1 2
```

Output:

```text
4 -1
```

## Problem 3: binary search on the answer (Koko eating bananas)
Piles of bananas; Koko eats at speed k per hour (one pile at a time). Find the **smallest k** that finishes in h hours. "Can she finish at speed k?" is **no, no, no, yes, yes**: binary search for the first yes.

**How it works, step by step**

Binary search over the speeds, not over the piles `[3, 6, 7, 11]`:

The boxes are speeds 1 to 11. Green = finishes in 8 hours, red = too slow.

```steps
1 2 3 4 5 6 7 8 9 10 11 :: l=0 mid=5 r=10 :: Speed 6: 1 + 1 + 2 + 2 = 6 hours → works, try slower: r = mid :: g=5 noindex
1 2 3 4 5 6 7 8 9 10 11 :: l=0 mid=2 r=5 :: Speed 3: 1 + 2 + 3 + 4 = 10 hours → too slow: l = mid + 1 :: r=2 dim=6,7,8,9,10 noindex
1 2 3 4 5 6 7 8 9 10 11 :: l=3 mid=4 r=5 :: Speed 5: 1 + 2 + 2 + 3 = 8 hours → works, try slower: r = mid :: g=4 dim=0,1,2,6,7,8,9,10 noindex
1 2 3 4 5 6 7 8 9 10 11 :: l=3 mid=3 r=4 :: Speed 4: 1 + 2 + 2 + 3 = 8 hours → works, try slower: r = mid :: g=3 dim=0,1,2,5,6,7,8,9,10 noindex
1 2 3 4 5 6 7 8 9 10 11 :: l=r=3 :: l = r = **4**: the smallest speed that works. :: g=3 dim=0,1,2,4,5,6,7,8,9,10 noindex
```

```python
piles = list(map(int, input().split()))
h = int(input())

def hours(k):
    return sum((p + k - 1) // k for p in piles)   # ceil(p / k) without floats

lo, hi = 1, max(piles)
while lo < hi:
    mid = (lo + hi) // 2
    if hours(mid) <= h:
        hi = mid              # works: maybe a smaller speed works too
    else:
        lo = mid + 1          # too slow
print(lo)
```

Input:

```input
3 6 7 11
8
```

Output:

```text
4
```

**Spot this pattern** when the question asks for the "minimum capacity / speed / days / largest minimum distance" and checking one value is easy.

## Problem 4: integer square root

**How it works, step by step**

n = 27: find the biggest `mid` with `mid × mid ≤ 27`:

| Range l..r | mid | mid² | Action | Answer so far |
|---|---|---|---|---|
| 0..27 | 13 | 169 | > 27: go left | 0 |
| 0..12 | 6 | 36 | > 27: go left | 0 |
| 0..5 | 2 | 4 | ≤ 27: save, go right | 2 |
| 3..5 | 4 | 16 | ≤ 27: save, go right | 4 |
| 5..5 | 5 | 25 | ≤ 27: save, go right | 5 |

```python
n = int(input())
lo, hi, ans = 0, n, 0
while lo <= hi:
    mid = (lo + hi) // 2
    if mid * mid <= n:
        ans = mid             # mid works; try bigger
        lo = mid + 1
    else:
        hi = mid - 1
print(ans)
import math
print(math.isqrt(n))
```

Input:

```input
27
```

Output:

```text
5
5
```

## Problem 5: peak element and minimum in a rotated list

```python
def find_peak(a):                 # a[i] bigger than both neighbours
    lo, hi = 0, len(a) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if a[mid] < a[mid + 1]:   # uphill to the right: a peak is there
            lo = mid + 1
        else:
            hi = mid
    return lo

def find_min_rotated(a):
    lo, hi = 0, len(a) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if a[mid] > a[hi]:        # the drop is on the right
            lo = mid + 1
        else:
            hi = mid
    return a[lo]

print(find_peak([1, 3, 20, 4, 1, 0]), find_min_rotated([4, 5, 6, 7, 0, 1, 2]))
```

Output:

```text
2 0
```

## Problem 6: allocate books / split array (minimise the largest sum)

```python
pages = [12, 34, 67, 90]
students = 2

def need(limit):                  # students needed if nobody reads more than limit
    count, cur = 1, 0
    for p in pages:
        if cur + p > limit:
            count += 1
            cur = 0
        cur += p
    return count

lo, hi = max(pages), sum(pages)
while lo < hi:
    mid = (lo + hi) // 2
    if need(mid) <= students:
        hi = mid
    else:
        lo = mid + 1
print(lo)
```

Output:

```text
113
```

## Try yourself
1. Count how many times a number appears in a sorted list (O(log n)).
2. Search in a 2D matrix whose rows continue each other (treat it as one sorted list).
3. Minimum days to make m bouquets.

<!-- practice-link -->
**Next:** [Binary Search: practice questions](06_binary_search_practice.md), 15 LeetCode problems by level (Infosys/Accenture, Zoho, Google/Amazon).
