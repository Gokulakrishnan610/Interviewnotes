# 07 – Kadane, Greedy and Intervals

**Greedy:** make the choice that looks best **right now** and never go back. It works only when you can argue that a locally best choice never hurts later; otherwise use [DP](14_dynamic_programming.md).

## Problem 1: maximum subarray sum (Kadane's algorithm)
At each number decide: **extend** the current subarray, or **start fresh** here (when the sum so far is negative, it only drags you down).

**How it works, step by step**

Shaded = the subarray that `current` is the sum of.

```steps
-2 1 -3 4 -1 2 1 -5 4 :: i=0 :: Start: current = -2, best = -2 :: win=0..0
-2 1 -3 4 -1 2 1 -5 4 :: i=1 :: start fresh (the old part was negative): current = 1, best = 1 :: win=1..1
-2 1 -3 4 -1 2 1 -5 4 :: i=2 :: extend: current = -2, best = 1 :: win=1..2
-2 1 -3 4 -1 2 1 -5 4 :: i=3 :: start fresh (the old part was negative): current = 4, best = 4 :: win=3..3
-2 1 -3 4 -1 2 1 -5 4 :: i=4 :: extend: current = 3, best = 4 :: win=3..4
-2 1 -3 4 -1 2 1 -5 4 :: i=5 :: extend: current = 5, best = 5 :: win=3..5
-2 1 -3 4 -1 2 1 -5 4 :: i=6 :: extend: current = 6, best = 6 :: win=3..6
-2 1 -3 4 -1 2 1 -5 4 :: i=7 :: extend: current = 1, best = 6 :: win=3..7
-2 1 -3 4 -1 2 1 -5 4 :: i=8 :: extend: current = 5, best = 6 :: win=3..8
-2 1 -3 4 -1 2 1 -5 4 ::  :: Best subarray `[4, -1, 2, 1]` = **6** :: g=3..6
```

```python
a = list(map(int, input().split()))
current = best = a[0]
start = best_l = best_r = 0
for i in range(1, len(a)):
    if current + a[i] < a[i]:          # the old part is negative: start fresh
        current = a[i]
        start = i
    else:
        current += a[i]
    if current > best:
        best, best_l, best_r = current, start, i
print(best, a[best_l:best_r + 1])
```

Input:

```input
-2 1 -3 4 -1 2 1 -5 4
```

Output:

```text
6 [4, -1, 2, 1]
```

## Problem 2: best time to buy and sell a stock (once)

**How it works, step by step**

`price = [7, 1, 5, 3, 6, 4]`:

Blue = the cheapest day so far (the day to buy).

```steps
7 1 5 3 6 4 :: buy/today=0 :: Cheapest so far 7. Sell today at 7 → profit 0. Best 0. :: b=0 dim=1..5
7 1 5 3 6 4 :: buy/today=1 :: Cheapest so far 1. Sell today at 1 → profit 0. Best 0. :: b=1 dim=2..5
7 1 5 3 6 4 :: buy=1 today=2 :: Cheapest so far 1. Sell today at 5 → profit 4. Best 4. :: b=1 dim=3..5
7 1 5 3 6 4 :: buy=1 today=3 :: Cheapest so far 1. Sell today at 3 → profit 2. Best 4. :: b=1 dim=4..5
7 1 5 3 6 4 :: buy=1 today=4 :: Cheapest so far 1. Sell today at 6 → profit 5. Best 5. :: b=1 dim=5..5
7 1 5 3 6 4 :: buy=1 today=5 :: Cheapest so far 1. Sell today at 4 → profit 3. Best 5. :: b=1
```

```python
price = list(map(int, input().split()))
cheapest = price[0]
profit = 0
for p in price:
    cheapest = min(cheapest, p)          # best day to buy so far
    profit = max(profit, p - cheapest)   # sell today?
print(profit)
```

Input:

```input
7 1 5 3 6 4
```

Output:

```text
5
```

## Problem 3: merge overlapping intervals
Sort by start. If the next interval starts **before the current one ends**, they overlap: stretch the end.

**How it works, step by step**

```mermaid
flowchart LR
    A["1, 3"] -- "2 ≤ 3 : overlap" --> M["1, 6"]:::ok
    B["2, 6"] --> M
    M -- "8 > 6 : gap" --> C["8, 10"]:::ok
    C -- "15 > 10 : gap" --> D["15, 18"]:::ok
classDef ok fill:#2e7d32,color:#fff,stroke:#1b5e20
```

After sorting by start: `[1,3] [2,6] [8,10] [15,18]`.

| Next (sorted by start) | Decision | Current | Saved |
|---|---|---|---|
| `[1, 3]` | first interval | `[1, 3]` |  |
| `[2, 6]` | starts at 2 ≤ end 3: overlap, extend | `[1, 6]` |  |
| `[8, 10]` | starts at 8 > end 6: save current, start new | `[8, 10]` | `[1, 6]` |
| `[15, 18]` | starts at 15 > end 10: save current, start new | `[15, 18]` | `[1, 6]` `[8, 10]` |
| (end) | save the last one |  | `[1, 6]` `[8, 10]` `[15, 18]` |

```python
n = int(input())
iv = [list(map(int, input().split())) for _ in range(n)]
iv.sort(key=lambda x: x[0])
merged = [iv[0]]
for s, e in iv[1:]:
    if s <= merged[-1][1]:                    # overlap
        merged[-1][1] = max(merged[-1][1], e)
    else:
        merged.append([s, e])
print(merged)
```

Input:

```input
4
8 10
1 3
2 6
15 18
```

Output:

```text
[[1, 6], [8, 10], [15, 18]]
```

## Problem 4: the most meetings in one room
Sort by **end time** and always take the meeting that finishes first: it leaves the most room for the rest.

**How it works, step by step**

Meetings sorted by end time. Take a meeting only if it starts after the last chosen one ends:

| Meeting (sorted by end) | Starts after last end? | Decision | Last end | Count |
|---|---|---|---|---|
| `[1, 2]` | 1 > -1 | take | 2 | 1 |
| `[3, 4]` | 3 > 2 | take | 4 | 2 |
| `[0, 6]` | 0 ≤ 4 | skip (clashes) | 4 | 2 |
| `[5, 7]` | 5 > 4 | take | 7 | 3 |
| `[8, 9]` | 8 > 7 | take | 9 | 4 |
| `[5, 9]` | 5 ≤ 9 | skip (clashes) | 9 | 4 |

```python
start = [1, 3, 0, 5, 8, 5]
end = [2, 4, 6, 7, 9, 9]
meetings = sorted(zip(start, end), key=lambda m: m[1])
count = 0
last_end = -1
chosen = []
for s, e in meetings:
    if s > last_end:
        count += 1
        last_end = e
        chosen.append((s, e))
print(count, chosen)
```

Output:

```text
4 [(1, 2), (3, 4), (5, 7), (8, 9)]
```

## Problem 5: jump game and minimum platforms

```python
def can_jump(a):                   # a[i] = max jump from i
    reach = 0
    for i, x in enumerate(a):
        if i > reach:
            return False
        reach = max(reach, i + x)
    return True

def platforms(arr, dep):           # most trains at the station at once
    arr, dep = sorted(arr), sorted(dep)
    i = j = cur = best = 0
    while i < len(arr):
        if arr[i] <= dep[j]:
            cur += 1
            i += 1
        else:
            cur -= 1
            j += 1
        best = max(best, cur)
    return best

print(can_jump([2, 3, 1, 1, 4]), can_jump([3, 2, 1, 0, 4]))
print(platforms([900, 940, 950, 1100, 1500, 1800], [910, 1200, 1120, 1130, 1900, 2000]))
```

Output:

```text
True False
3
```

## Problem 6: fewest coins (greedy works only for "nice" coin systems)

```python
def greedy_coins(coins, amount):
    used = []
    for c in sorted(coins, reverse=True):
        while amount >= c:
            amount -= c
            used.append(c)
    return used

print(greedy_coins([1, 2, 5, 10, 20, 50, 100, 500, 2000], 2789))
print(greedy_coins([1, 3, 4], 6), "but the best is [3, 3]")
```

Output:

```text
[2000, 500, 100, 100, 50, 20, 10, 5, 2, 2]
[4, 1, 1] but the best is [3, 3]
```

Greedy fails for coins `{1, 3, 4}`: that is why [coin change is a DP problem](14_dynamic_programming.md).

## Try yourself
1. Maximum product subarray (keep both the max and the min so far).
2. Insert an interval into a sorted list of intervals and merge.
3. Gas station: find the start index to complete a circle.

<!-- practice-link -->
**Next:** [Kadane, Greedy and Intervals: practice questions](07_kadane_greedy_intervals_practice.md), 16 LeetCode problems by level (Infosys/Accenture, Zoho, Google/Amazon).
