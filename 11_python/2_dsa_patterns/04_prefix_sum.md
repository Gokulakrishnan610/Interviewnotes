# 04 – Prefix Sum

**Idea:** `prefix[i]` = sum of the first i numbers. Then the sum of any range `a[l..r]` is `prefix[r + 1] − prefix[l]`, in O(1).

```
a      =    [3, 1, 4, 1, 5]
prefix = [0, 3, 4, 8, 9, 14]      prefix[0] = 0 makes the formula work for l = 0
```

In Python: `from itertools import accumulate` then `prefix = [0] + list(accumulate(a))`.

## Problem 1: many range-sum questions

**How it works, step by step**

Each question uses two boxes of the prefix array, so it takes O(1).

```steps
0 3 4 8 9 14 ::  :: The prefix array: `prefix[i]` = sum of the first i numbers of `a = [3, 1, 4, 1, 5]`.
3 1 4 1 5 :: l=1 r=3 :: Question: sum of `a[1..3]` :: win=1..3
0 3 4 8 9 14 :: p[1]=1 p[4]=4 :: Answer: `prefix[4] − prefix[1]` = 9 − 3 = **6** :: g=1,4
3 1 4 1 5 :: l=0 r=4 :: Question: sum of `a[0..4]` :: win=0..4
0 3 4 8 9 14 :: p[0]=0 p[5]=5 :: Answer: `prefix[5] − prefix[0]` = 14 − 0 = **14** :: g=0,5
3 1 4 1 5 :: l=2 r=2 :: Question: sum of `a[2..2]` :: win=2..2
0 3 4 8 9 14 :: p[2]=2 p[3]=3 :: Answer: `prefix[3] − prefix[2]` = 8 − 4 = **4** :: g=2,3
```

```python
a = list(map(int, input().split()))
q = int(input())
prefix = [0]
for x in a:
    prefix.append(prefix[-1] + x)
for _ in range(q):
    l, r = map(int, input().split())
    print(prefix[r + 1] - prefix[l])
```

Input:

```input
3 1 4 1 5
3
1 3
0 4
2 2
```

Output:

```text
6
14
4
```

## Problem 2: count the subarrays with sum k (negatives allowed)
A subarray `(j, i]` sums to k when `prefix_i − prefix_j = k`, so **count how many earlier running sums equal `running − k`**.

**How it works, step by step**

`a = [1, 2, 3]`, k = 3:

We remember every running sum seen so far (starting with 0).

```steps
1 2 3 :: i=0 :: Running sum 1. Need 1 − 3 = -2: not among the sums seen [0]. count = 0 :: win=0..0
1 2 3 :: i=1 :: Running sum 3. Need 3 − 3 = 0, seen before → the green part `a[0..1]` adds up to 3. count = 1 :: g=0..1
1 2 3 :: i=2 :: Running sum 6. Need 6 − 3 = 3, seen before → the green part `a[2..2]` adds up to 3. count = 2 :: g=2..2
```

```python
a = list(map(int, input().split()))
k = int(input())
seen = {0: 1}          # running sum 0 has been seen once (the empty start)
running = 0
count = 0
for x in a:
    running += x
    count += seen.get(running - k, 0)
    seen[running] = seen.get(running, 0) + 1
print(count)
```

Input:

```input
1 2 3
3
```

Output:

```text
2
```

## Problem 3: equilibrium index (left sum = right sum)

**How it works, step by step**

`a = [1, 7, 3, 6, 5, 6]`:

Blue = left of i, orange = right of i. Total = 28.

```steps
1 7 3 6 5 6 :: i=0 :: left sum 0, right sum 28 − 0 − 1 = 27: not equal. :: o=1..5
1 7 3 6 5 6 :: i=1 :: left sum 1, right sum 28 − 1 − 7 = 20: not equal. :: b=0..0 o=2..5
1 7 3 6 5 6 :: i=2 :: left sum 8, right sum 28 − 8 − 3 = 17: not equal. :: b=0..1 o=3..5
1 7 3 6 5 6 :: i=3 :: left 11 = right 11: **index 3** is the answer. :: b=0..2 g=3 o=4..5
```

```python
a = list(map(int, input().split()))
total = sum(a)
left = 0
answer = -1
for i, x in enumerate(a):
    if left == total - left - x:      # right sum = total − left − a[i]
        answer = i
        break
    left += x
print(answer)
```

Input:

```input
1 7 3 6 5 6
```

Output:

```text
3
```

## Problem 4: product of everything except itself, without division

**How it works, step by step**

`a = [1, 2, 3, 4]`:

Blue = numbers on the left of i, orange = on the right. Pass 1 stores the blue product, pass 2 multiplies in the orange one.

```steps
1 2 3 4 :: i=0 :: left product 1 × right product 24 = **24** :: o=1..3
1 2 3 4 :: i=1 :: left product 1 × right product 12 = **12** :: b=0..0 o=2..3
1 2 3 4 :: i=2 :: left product 2 × right product 4 = **8** :: b=0..1 o=3..3
1 2 3 4 :: i=3 :: left product 6 × right product 1 = **6** :: b=0..2
```

```python
a = list(map(int, input().split()))
n = len(a)
ans = [1] * n
left = 1
for i in range(n):                  # pass 1: product of everything on the left
    ans[i] = left
    left *= a[i]
right = 1
for i in range(n - 1, -1, -1):      # pass 2: times the product on the right
    ans[i] *= right
    right *= a[i]
print(ans)
```

Input:

```input
1 2 3 4
```

Output:

```text
[24, 12, 8, 6]
```

## Problem 5: 2D prefix sum (sum of any rectangle in O(1))
`P[r][c]` = sum of the rectangle from (0, 0) to (r − 1, c − 1).

```python
g = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
R, C = len(g), len(g[0])
P = [[0] * (C + 1) for _ in range(R + 1)]
for r in range(R):
    for c in range(C):
        P[r + 1][c + 1] = g[r][c] + P[r][c + 1] + P[r + 1][c] - P[r][c]

def rect(r1, c1, r2, c2):           # inclusive corners
    return P[r2 + 1][c2 + 1] - P[r1][c2 + 1] - P[r2 + 1][c1] + P[r1][c1]

print(rect(1, 1, 2, 2), rect(0, 0, 2, 2), rect(0, 1, 1, 2))
```

Output:

```text
28 45 16
```

## Problem 6: longest subarray with equal 0s and 1s
Treat 0 as −1. Equal counts means a range sum of 0, so look for the **earliest** index with the same running sum.

```python
a = list(map(int, input().split()))
first = {0: -1}
running = 0
best = 0
for i, x in enumerate(a):
    running += 1 if x == 1 else -1
    if running in first:
        best = max(best, i - first[running])
    else:
        first[running] = i          # keep only the first time: gives the longest
print(best)
```

Input:

```input
0 1 1 0 1 1 1 0
```

Output:

```text
4
```

## Try yourself
1. Count subarrays whose sum is divisible by k. *(Store running sum % k.)*
2. Running average of a stream of numbers.
3. Range additions: add v to a[l..r] for many queries, then print the list. *(Difference array.)*

<!-- practice-link -->
**Next:** [Prefix Sum: practice questions](04_prefix_sum_practice.md), 12 LeetCode problems by level (Infosys/Accenture, Zoho, Google/Amazon).
