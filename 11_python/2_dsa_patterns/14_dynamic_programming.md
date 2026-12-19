# 14 – Dynamic Programming (DP)

**DP = recursion + remembering answers.** Use it when a problem breaks into **smaller versions of itself** that **repeat** (overlapping subproblems), and the best answer is built from the best answers to the smaller ones.

**Clues:** "number of ways", "minimum/maximum cost", "can you reach", "longest/shortest sequence", and choices that affect later choices.

## The 4 steps
1. **State:** what does `dp[i]` (or `dp[i][j]`) mean? Say it in words.
2. **Transition:** how is `dp[i]` built from smaller states?
3. **Base cases:** the smallest states you know directly.
4. **Order:** fill the table so that every state you need is already filled (or use recursion + `@cache`).

In Python, **top-down** DP is very short: write the recursion and add `@functools.cache`.

## Problem 1: Fibonacci in three ways

**How it works, step by step**

The plain recursion for `fib(5)`. Red calls repeat work that was already done somewhere else:

```mermaid
flowchart TD
    f5["fib 5"] --> f4["fib 4"]
    f5 --> f3a["fib 3"]:::bad
    f4 --> f3b["fib 3"]
    f4 --> f2a["fib 2"]:::bad
    f3b --> f2b["fib 2"]
    f3b --> f1a["fib 1"]
    f2b --> f1b["fib 1"]
    f2b --> f0a["fib 0"]
    f2a --> f1c["fib 1"]:::bad
    f2a --> f0b["fib 0"]:::bad
    f3a --> f2c["fib 2"]:::bad
    f3a --> f1d["fib 1"]:::bad
    f2c --> f1e["fib 1"]:::bad
    f2c --> f0c["fib 0"]:::bad
classDef bad fill:#b71c1c,color:#fff,stroke:#7f0000
```

With memo or a table, each value is computed once:

```mermaid
flowchart LR
    d0["dp 0 = 0"] --> d1["dp 1 = 1"] --> d2["dp 2 = 1"] --> d3["dp 3 = 2"] --> d4["dp 4 = 3"] --> d5["dp 5 = 5"]:::ok
classDef ok fill:#2e7d32,color:#fff,stroke:#1b5e20
```

15 calls become 6 values. For `fib(20)` it is 21891 calls against 21 values.

```python
from functools import cache

calls = 0
def fib_plain(n):                       # 1. plain recursion: O(2^n)
    global calls
    calls += 1
    return n if n < 2 else fib_plain(n - 1) + fib_plain(n - 2)

@cache
def fib_memo(n):                        # 2. top-down: recursion + cache, O(n)
    return n if n < 2 else fib_memo(n - 1) + fib_memo(n - 2)

def fib_table(n):                       # 3. bottom-up: fill a table, O(n)
    dp = [0] * (n + 1)
    if n > 0:
        dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[n]

n = int(input())
print(fib_plain(n), calls)
print(fib_memo(n), fib_table(n))
```

Input:

```input
20
```

Output:

```text
6765 21891
6765 6765
```

## Problem 2: house robber
You can't rob two neighbouring houses. `dp[i]` = the most money from houses `0..i`: either skip house i (`dp[i-1]`) or rob it (`dp[i-2] + a[i]`).

**How it works, step by step**

`a = [2, 7, 9, 3, 1]`:

| House | Money | Skip it (best up to previous) | Rob it (best two back + money) | Best | Choice |
|---|---|---|---|---|---|
| 0 | 2 | 0 | 0 + 2 = 2 | 2 | rob |
| 1 | 7 | 2 | 0 + 7 = 7 | 7 | rob |
| 2 | 9 | 7 | 2 + 9 = 11 | 11 | rob |
| 3 | 3 | 11 | 7 + 3 = 10 | 11 | skip |
| 4 | 1 | 11 | 11 + 1 = 12 | 12 | rob |

Best plan: rob houses 0, 2 and 4: 2 + 9 + 1 = 12.

```python
a = list(map(int, input().split()))
prev2, prev1 = 0, 0                   # dp[i-2], dp[i-1]: only two values are needed
for x in a:
    prev2, prev1 = prev1, max(prev1, prev2 + x)
print(prev1)
```

Input:

```input
2 7 9 3 1
```

Output:

```text
12
```

## Problem 3: coin change (fewest coins)
`dp[x]` = fewest coins that make amount x. For each coin c: `dp[x] = min(dp[x], dp[x - c] + 1)`.

**How it works, step by step**

coins `[1, 3, 4]`, amount 6. Fill `dp` from 0 upward:

| Amount x | Try each coin last | dp[x] (fewest) | One best way |
|---|---|---|---|
| 0 | base case | 0 | – |
| 1 | coin 1: dp[0] + 1 = 1 | 1 | 1 + make 0 |
| 2 | coin 1: dp[1] + 1 = 2 | 2 | 1 + make 1 |
| 3 | coin 1: dp[2] + 1 = 3; coin 3: dp[0] + 1 = 1 | 1 | 3 + make 0 |
| 4 | coin 1: dp[3] + 1 = 2; coin 3: dp[1] + 1 = 2; coin 4: dp[0] + 1 = 1 | 1 | 4 + make 0 |
| 5 | coin 1: dp[4] + 1 = 2; coin 3: dp[2] + 1 = 3; coin 4: dp[1] + 1 = 2 | 2 | 1 + make 4 |
| 6 | coin 1: dp[5] + 1 = 3; coin 3: dp[3] + 1 = 2; coin 4: dp[2] + 1 = 3 | 2 | 3 + make 3 |

```python
coins = list(map(int, input().split()))
amount = int(input())
INF = float("inf")
dp = [0] + [INF] * amount
for x in range(1, amount + 1):
    for c in coins:
        if c <= x and dp[x - c] + 1 < dp[x]:
            dp[x] = dp[x - c] + 1
print(dp[amount] if dp[amount] != INF else -1)
```

Input:

```input
1 3 4
6
```

Output:

```text
2
```

**Number of ways** instead of the fewest coins: `ways[0] = 1`, then for each coin c (outer loop) and each x from c upward, `ways[x] += ways[x - c]`.

## Problem 4: 0/1 knapsack
Each item can be taken **once**. `dp[w]` = best value with capacity w. Loop w **downwards**, so an item isn't used twice.

**How it works, step by step**

Items (weight, value): (1, 1), (3, 4), (4, 5), (5, 7), capacity 7. The `dp` row after each item:

| After item | w=0 | w=1 | w=2 | w=3 | w=4 | w=5 | w=6 | w=7 |
|---|---|---|---|---|---|---|---|---|
| (no items) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| + item 0 (w 1, v 1) | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| + item 1 (w 3, v 4) | 0 | 1 | 1 | 4 | 5 | 5 | 5 | 5 |
| + item 2 (w 4, v 5) | 0 | 1 | 1 | 4 | 5 | 6 | 6 | 9 |
| + item 3 (w 5, v 7) | 0 | 1 | 1 | 4 | 5 | 7 | 8 | 9 |

Answer `dp[7] = 9`: take the items of weight 3 and 4 (values 4 + 5).

```python
weight = [1, 3, 4, 5]
value = [1, 4, 5, 7]
cap = 7
dp = [0] * (cap + 1)
for i in range(len(weight)):
    for w in range(cap, weight[i] - 1, -1):     # downwards!
        dp[w] = max(dp[w], dp[w - weight[i]] + value[i])
print(dp[cap])
```

Output:

```text
9
```

## Problem 5: longest common subsequence (LCS)
`dp[i][j]` = LCS of the first i letters of a and the first j letters of b. If the letters match: `1 + dp[i-1][j-1]`; otherwise the bigger of dropping one letter: `max(dp[i-1][j], dp[i][j-1])`.

**How it works, step by step**

`a = "abcde"` down the side, `b = "ace"` across the top. **Bold ↖** cells are letter matches (1 + the diagonal); every other cell copies the bigger of up or left:

|  | (empty) | a | c | e |
|---|---|---|---|---|
| (empty) | 0 | 0 | 0 | 0 |
| a | 0 | **1** ↖ | 1 | 1 |
| b | 0 | 1 | 1 | 1 |
| c | 0 | 1 | **2** ↖ | 2 |
| d | 0 | 1 | 2 | 2 |
| e | 0 | 1 | 2 | **3** ↖ |

The matches spell the answer: a, c, e → length 3.

```python
a = input().strip()
b = input().strip()
dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
for i in range(1, len(a) + 1):
    for j in range(1, len(b) + 1):
        if a[i - 1] == b[j - 1]:
            dp[i][j] = 1 + dp[i - 1][j - 1]
        else:
            dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
print(dp[len(a)][len(b)])
# walk back to get the actual subsequence
i, j, out = len(a), len(b), []
while i and j:
    if a[i - 1] == b[j - 1]:
        out.append(a[i - 1]); i -= 1; j -= 1
    elif dp[i - 1][j] >= dp[i][j - 1]:
        i -= 1
    else:
        j -= 1
print("".join(reversed(out)))
```

Input:

```input
abcde
ace
```

Output:

```text
3
ace
```

## Problem 6: longest increasing subsequence (LIS)
`dp[i]` = length of the longest increasing subsequence **ending at i** = 1 + the best `dp[j]` with `j < i` and `a[j] < a[i]`. O(n²). (O(n log n) with `bisect` below.)

**How it works, step by step**

`a = [10, 9, 2, 5, 3, 7, 101, 18]`:

| i | a[i] | Smaller numbers before it | Best one to extend | dp[i] | Best |
|---|---|---|---|---|---|
| 0 | 10 | none | – | 1 | 1 |
| 1 | 9 | none | – | 1 | 1 |
| 2 | 2 | none | – | 1 | 1 |
| 3 | 5 | 2 | after 2 (dp 1) | 2 | 2 |
| 4 | 3 | 2 | after 2 (dp 1) | 2 | 2 |
| 5 | 7 | 2, 5, 3 | after 5 (dp 2) | 3 | 3 |
| 6 | 101 | 10, 9, 2, 5, 3, 7 | after 7 (dp 3) | 4 | 4 |
| 7 | 18 | 10, 9, 2, 5, 3, 7 | after 7 (dp 3) | 4 | 4 |

One longest one: 2, 3, 7, 18 (length 4).

```python
import bisect

a = list(map(int, input().split()))
dp = [1] * len(a)
for i in range(len(a)):
    for j in range(i):
        if a[j] < a[i]:
            dp[i] = max(dp[i], dp[j] + 1)
print(max(dp))

tails = []                       # tails[k] = smallest end of an increasing run of length k+1
for x in a:
    k = bisect.bisect_left(tails, x)
    if k == len(tails):
        tails.append(x)
    else:
        tails[k] = x
print(len(tails))
```

Input:

```input
10 9 2 5 3 7 101 18
```

Output:

```text
4
4
```

## Problem 7: climbing stairs, grid paths and edit distance

```python
from functools import cache

def stairs(n):                     # 1 or 2 steps at a time
    a, b = 1, 1
    for _ in range(n):
        a, b = b, a + b
    return a

def grid_paths(r, c):              # only right or down
    dp = [[1] * c for _ in range(r)]
    for i in range(1, r):
        for j in range(1, c):
            dp[i][j] = dp[i - 1][j] + dp[i][j - 1]
    return dp[-1][-1]

def edit_distance(a, b):           # insert, delete, replace
    @cache
    def go(i, j):
        if i == len(a):
            return len(b) - j
        if j == len(b):
            return len(a) - i
        if a[i] == b[j]:
            return go(i + 1, j + 1)
        return 1 + min(go(i + 1, j), go(i, j + 1), go(i + 1, j + 1))
    return go(0, 0)

print(stairs(5), grid_paths(3, 7), edit_distance("horse", "ros"))
```

Output:

```text
8 28 3
```

## Problem 8: partition into two equal-sum halves (subset sum)

```python
a = [1, 5, 11, 5]
total = sum(a)
if total % 2:
    print(False)
else:
    can = {0}                       # all sums reachable so far
    for x in a:
        can |= {s + x for s in can}
    print(total // 2 in can)
```

Output:

```text
True
```

## Try yourself
1. Longest palindromic subsequence (LCS of the string and its reverse).
2. Maximum sum of non-adjacent elements in a circle (house robber II).
3. Word break: can a string be split into dictionary words?
4. Minimum path sum in a grid.

<!-- practice-link -->
**Next:** [Dynamic Programming: practice questions](14_dynamic_programming_practice.md), 23 LeetCode problems by level (Infosys/Accenture, Zoho, Google/Amazon).
