# 02 – Two Pointers

**Idea:** keep two indexes and move them cleverly, instead of checking every pair. O(n²) becomes O(n).

| Type | Movement | Used for |
|---|---|---|
| Opposite ends | `l →   ← r` | Sorted pair sum, palindrome, reverse, container |
| Same direction | `slow →  fast →→` | Remove duplicates, move zeros, partition |

## Template

```python
l, r = 0, len(a) - 1
while l < r:
    # look at a[l] and a[r]
    # then move l += 1 or r -= 1
    pass
```

## Problem 1: pair with a given sum in a sorted array
**Brute force:** two loops, O(n²).

**Better:** if the sum is too small, move `l` right to get a bigger number. If it is too big, move `r` left to get a smaller one.

**How it works, step by step**

`a = [1, 3, 4, 6, 8, 11]`, target 10:

```steps
1 3 4 6 8 11 :: L=0 R=5 :: 1 + 11 = 12 > 10: too big, **R moves left** (smaller number).
1 3 4 6 8 11 :: L=0 R=4 :: 1 + 8 = 9 < 10: too small, **L moves right** (bigger number).
1 3 4 6 8 11 :: L=1 R=4 :: 3 + 8 = 11 > 10: too big, **R moves left** (smaller number).
1 3 4 6 8 11 :: L=1 R=3 :: 3 + 6 = 9 < 10: too small, **L moves right** (bigger number).
1 3 4 6 8 11 :: L=2 R=3 :: 4 + 6 = **10**: found, print it. Move both. :: g=2,3
1 3 4 6 8 11 :: L=3 R=2 :: L has passed R: every pair has been considered. Stop. :: dim=0..5
```

```python
a = list(map(int, input().split()))
target = int(input())
l, r = 0, len(a) - 1
while l < r:
    s = a[l] + a[r]
    if s == target:
        print(a[l], "+", a[r])
        l += 1
        r -= 1
    elif s < target:
        l += 1
    else:
        r -= 1
```

Input:

```input
1 3 4 6 8 11
10
```

Output:

```text
4 + 6
```

**Why is it safe to drop a number?** If `a[l] + a[r]` is too small even with the biggest remaining number `a[r]`, then `a[l]` can't work with anything else either.

## Problem 2: remove duplicates from a sorted list (in place)
`slow` marks the end of the unique part; `fast` explores.

**How it works, step by step**

`a = [1, 1, 2, 2, 2, 3]`:

Green = the unique part found so far.

```steps
1 1 2 2 2 3 :: slow=0 :: Start: `a[0]` is the first unique value. :: g=0
1 1 2 2 2 3 :: slow=0 fast=1 :: `a[fast]` = 1 equals `a[slow]`: duplicate, skip. :: g=0..0
1 2 2 2 2 3 :: slow=1 fast=2 :: `a[fast]` = 2 is new: slow moves to 1 and gets 2. :: g=0..1
1 2 2 2 2 3 :: slow=1 fast=3 :: `a[fast]` = 2 equals `a[slow]`: duplicate, skip. :: g=0..1
1 2 2 2 2 3 :: slow=1 fast=4 :: `a[fast]` = 2 equals `a[slow]`: duplicate, skip. :: g=0..1
1 2 3 2 2 3 :: slow=2 fast=5 :: `a[fast]` = 3 is new: slow moves to 2 and gets 3. :: g=0..2
1 2 3 2 2 3 :: slow=2 :: Done. The green part `0..2` is the answer: 1 2 3 :: g=0..2 dim=3..5
```

```python
a = list(map(int, input().split()))
slow = 0
for fast in range(1, len(a)):
    if a[fast] != a[slow]:
        slow += 1
        a[slow] = a[fast]
print(*a[:slow + 1])
```

Input:

```input
1 1 2 2 2 3
```

Output:

```text
1 2 3
```

## Problem 3: container with most water
Choose two walls that hold the most water: `area = width × shorter wall`.

**Idea:** start with the widest pair. Always move the **shorter** wall: keeping it can never give more water at a smaller width.

**How it works, step by step**

`h = [1, 8, 6, 2, 5, 4, 8, 3, 7]`:

The values are wall heights; the shaded part is the water between the two walls.

```steps
1 8 6 2 5 4 8 3 7 :: L=0 R=8 :: width 8 × shorter 1 = 8, best 8. The left wall is shorter: **L moves**. :: win=0..8
1 8 6 2 5 4 8 3 7 :: L=1 R=8 :: width 7 × shorter 7 = 49, best 49. The right wall is shorter or equal: **R moves**. :: win=1..8
1 8 6 2 5 4 8 3 7 :: L=1 R=7 :: width 6 × shorter 3 = 18, best 49. The right wall is shorter or equal: **R moves**. :: win=1..7
1 8 6 2 5 4 8 3 7 :: L=1 R=6 :: width 5 × shorter 8 = 40, best 49. The right wall is shorter or equal: **R moves**. :: win=1..6
1 8 6 2 5 4 8 3 7 :: L=1 R=5 :: width 4 × shorter 4 = 16, best 49. The right wall is shorter or equal: **R moves**. :: win=1..5
1 8 6 2 5 4 8 3 7 :: L=1 R=4 :: width 3 × shorter 5 = 15, best 49. The right wall is shorter or equal: **R moves**. :: win=1..4
1 8 6 2 5 4 8 3 7 :: L=1 R=3 :: width 2 × shorter 2 = 4, best 49. The right wall is shorter or equal: **R moves**. :: win=1..3
1 8 6 2 5 4 8 3 7 :: L=1 R=2 :: width 1 × shorter 6 = 6, best 49. The right wall is shorter or equal: **R moves**. :: win=1..2
```

```python
h = list(map(int, input().split()))
l, r = 0, len(h) - 1
best = 0
while l < r:
    area = (r - l) * min(h[l], h[r])
    best = max(best, area)
    if h[l] < h[r]:
        l += 1
    else:
        r -= 1
print(best)
```

Input:

```input
1 8 6 2 5 4 8 3 7
```

Output:

```text
49
```

## Problem 4: three numbers that add up to 0
Sort, fix one number `a[i]`, then use two pointers on the rest. O(n³) becomes O(n²).

**How it works, step by step**

After sorting: `[-4, -1, -1, 0, 1, 2]`. Fix `i`, then L and R look for a sum of 0:

Sorted array. Blue = the fixed first number `i`; L and R search the rest.

```steps
-4 -1 -1 0 1 2 :: i=0 L=1 R=5 :: -4 + -1 + 2 = -3 < 0: L moves right. :: b=0
-4 -1 -1 0 1 2 :: i=0 L=2 R=5 :: -4 + -1 + 2 = -3 < 0: L moves right. :: b=0
-4 -1 -1 0 1 2 :: i=0 L=3 R=5 :: -4 + 0 + 2 = -2 < 0: L moves right. :: b=0
-4 -1 -1 0 1 2 :: i=0 L=4 R=5 :: -4 + 1 + 2 = -1 < 0: L moves right. :: b=0
-4 -1 -1 0 1 2 :: i=1 L=2 R=5 :: -1 + -1 + 2 = **0**: print it, skip repeats, move both. :: g=1,2,5
-4 -1 -1 0 1 2 :: i=1 L=3 R=4 :: -1 + 0 + 1 = **0**: print it, skip repeats, move both. :: g=1,3,4
-4 -1 -1 0 1 2 :: i=2 :: `a[i]` = -1 is the same first number as before: skip it. :: dim=2
-4 -1 -1 0 1 2 :: i=3 L=4 R=5 :: 0 + 1 + 2 = 3 > 0: R moves left. :: b=3
```

```python
a = sorted(map(int, input().split()))
for i in range(len(a) - 2):
    if i > 0 and a[i] == a[i - 1]:
        continue                          # same first number as before: skip
    l, r = i + 1, len(a) - 1
    while l < r:
        s = a[i] + a[l] + a[r]
        if s < 0:
            l += 1
        elif s > 0:
            r -= 1
        else:
            print(a[i], a[l], a[r])
            while l < r and a[l] == a[l + 1]:   # skip repeated answers
                l += 1
            while l < r and a[r] == a[r - 1]:
                r -= 1
            l += 1
            r -= 1
```

Input:

```input
-1 0 1 2 -1 -4
```

Output:

```text
-1 -1 2
-1 0 1
```

## Problem 5: sort 0s, 1s and 2s in one pass (Dutch national flag)
0s go left, 2s go right, 1s stay in the middle.

**How it works, step by step**

`a = [2, 0, 2, 1, 1, 0]`:

Green = 0s (before `lo`), blue = 1s (`lo` to `mid − 1`), orange = 2s (after `hi`), white = not checked yet.

```steps
2 0 2 1 1 0 :: lo=0 mid=0 hi=5 :: `a[mid]` = 2: swap with `hi`, hi -= 1. mid stays: the value swapped in is not checked yet.
0 0 2 1 1 2 :: lo=0 mid=0 hi=4 :: `a[mid]` = 0: swap with `lo`, then lo += 1 and mid += 1. :: o=5..5
0 0 2 1 1 2 :: lo=1 mid=1 hi=4 :: `a[mid]` = 0: swap with `lo`, then lo += 1 and mid += 1. :: g=0..0 o=5..5
0 0 2 1 1 2 :: lo=2 mid=2 hi=4 :: `a[mid]` = 2: swap with `hi`, hi -= 1. mid stays: the value swapped in is not checked yet. :: g=0..1 o=5..5
0 0 1 1 2 2 :: lo=2 mid=2 hi=3 :: `a[mid]` = 1: already in the middle part, mid += 1. :: g=0..1 o=4..5
0 0 1 1 2 2 :: lo=2 mid=3 hi=3 :: `a[mid]` = 1: already in the middle part, mid += 1. :: g=0..1 b=2..2 o=4..5
0 0 1 1 2 2 :: lo=2 mid=4 hi=3 :: mid has passed hi: nothing is left unchecked. Sorted. :: g=0..1 b=2..3 o=4..5
```

```python
a = list(map(int, input().split()))
lo, mid, hi = 0, 0, len(a) - 1
while mid <= hi:
    if a[mid] == 0:
        a[lo], a[mid] = a[mid], a[lo]
        lo += 1
        mid += 1
    elif a[mid] == 1:
        mid += 1
    else:
        a[mid], a[hi] = a[hi], a[mid]
        hi -= 1                       # don't move mid: the swapped-in value isn't checked yet
print(a)
```

Input:

```input
2 0 2 1 1 0
```

Output:

```text
[0, 0, 1, 1, 2, 2]
```

## Problem 6: valid palindrome and longest palindromic substring

```python
s = input().strip()
# 1. palindrome check, ignoring non-letters, with two pointers
l, r = 0, len(s) - 1
ok = True
while l < r:
    if not s[l].isalnum():
        l += 1
    elif not s[r].isalnum():
        r -= 1
    else:
        if s[l].lower() != s[r].lower():
            ok = False
            break
        l += 1
        r -= 1
print(ok)

# 2. longest palindromic substring: expand around every centre
t = "".join(c.lower() for c in s if c.isalnum())
def expand(l, r):
    while l >= 0 and r < len(t) and t[l] == t[r]:
        l -= 1
        r += 1
    return t[l + 1:r]
best = ""
for i in range(len(t)):
    for cand in (expand(i, i), expand(i, i + 1)):   # odd and even length
        if len(cand) > len(best):
            best = cand
print(best)
```

Input:

```input
No lemon, no melon
```

Output:

```text
True
nolemonnomelon
```

## Try yourself
1. Squares of a sorted list in sorted order: `[-4, -1, 0, 3, 10]`. *(The biggest square is at one of the ends. Answer: 0 1 9 16 100)*
2. Move all zeros to the end, keeping the order of the others (same-direction pointers).
3. Trapping rain water for `[0,1,0,2,1,0,1,3,2,1,2,1]`. *(Answer: 6)*

<!-- practice-link -->
**Next:** [Two Pointers: practice questions](02_two_pointers_practice.md), 16 LeetCode problems by level (Infosys/Accenture, Zoho, Google/Amazon).
