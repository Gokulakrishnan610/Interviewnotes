# 10 – Heap and Top K (heapq)

A **heap** always gives you the **smallest** item in O(1), and adding or removing costs O(log n). Python's `heapq` works on a plain list, and it is a **min-heap**.

```python
import heapq
h = []
heapq.heappush(h, 5)       # add
heapq.heappop(h)           # remove and return the smallest
h[0]                       # peek at the smallest
heapq.heapify(a)           # turn a list into a heap in O(n)
```

**Max-heap trick:** push `-x`, and negate again when you pop.

**Top-k trick:** to keep the k **largest**, use a **min-heap of size k**: when it grows past k, pop the smallest. The top of the heap is then the k-th largest. O(n log k).

## Problem 1: kth largest element

**How it works, step by step**

`a = [3, 2, 1, 5, 6, 4]`, k = 2:

Green = inside the heap, faded = thrown away. The top of the heap (smallest green) is the answer.

```steps
3 2 1 5 6 4 :: i=0 :: Add 3. Heap [3], top 3 :: g=0
3 2 1 5 6 4 :: i=1 :: Add 2. Heap [2, 3], top 2 :: g=0,1
3 2 1 5 6 4 :: i=2 :: Add 1. 3 inside, remove the smallest: 1. Heap [2, 3], top 2 :: g=0,1 dim=2
3 2 1 5 6 4 :: i=3 :: Add 5. 3 inside, remove the smallest: 2. Heap [3, 5], top 3 :: g=0,3 dim=1,2
3 2 1 5 6 4 :: i=4 :: Add 6. 3 inside, remove the smallest: 3. Heap [5, 6], top 5 :: g=3,4 dim=0,1,2
3 2 1 5 6 4 :: i=5 :: Add 4. 3 inside, remove the smallest: 4. Heap [5, 6], top 5 :: g=3,4 dim=0,1,2,5
```

```python
import heapq

a = list(map(int, input().split()))
k = int(input())
h = []
for x in a:
    heapq.heappush(h, x)
    if len(h) > k:
        heapq.heappop(h)          # throw away the smallest
print(h[0])
print(heapq.nlargest(k, a)[-1])   # the one-line way
```

Input:

```input
3 2 1 5 6 4
2
```

Output:

```text
5
5
```

## Problem 2: top k frequent elements

**How it works, step by step**

| Add | Heap (lowest count on top) | Action |
|---|---|---|
| 1 (count 3) | 1 | size ≤ 2: keep |
| 2 (count 2) | 2, 1 | size ≤ 2: keep |
| 3 (count 1) | 3, 2, 1 | size 3 > 2: remove the top, 3 |
| (end) | 2, 1 | heappop prints 2 then 1 (least frequent first) |

Counts first: 1 → 3 times, 2 → 2 times, 3 → 1 time.

```python
import heapq
from collections import Counter

a = list(map(int, input().split()))
k = int(input())
count = Counter(a)
h = []
for num, c in count.items():
    heapq.heappush(h, (c, num))       # tuples compare by count first
    if len(h) > k:
        heapq.heappop(h)              # remove the least frequent
print(*[heapq.heappop(h)[1] for _ in range(len(h))])   # least frequent first
print([num for num, c in count.most_common(k)])         # the Counter way
```

Input:

```input
1 1 1 2 2 3
2
```

Output:

```text
2 1
[1, 2]
```

## Problem 3: merge k sorted lists
Put the **first** item of each list in the heap. Pop the smallest, print it, and push the **next** item from the same list.

**How it works, step by step**

Arrays `[1, 4, 7]`, `[2, 5]`, `[3, 6, 8]`. The heap always holds the front value of each array:

| Take smallest | Then | Heap values | Output so far |
|---|---|---|---|
| 1 (array 0) | push 4 (array 0) | `[2, 3, 4]` | 1 |
| 2 (array 1) | push 5 (array 1) | `[3, 4, 5]` | 1 2 |
| 3 (array 2) | push 6 (array 2) | `[4, 5, 6]` | 1 2 3 |
| 4 (array 0) | push 7 (array 0) | `[5, 6, 7]` | 1 2 3 4 |
| 5 (array 1) | array 1 finished | `[6, 7]` | 1 2 3 4 5 |
| 6 (array 2) | push 8 (array 2) | `[7, 8]` | 1 2 3 4 5 6 |
| 7 (array 0) | array 0 finished | `[8]` | 1 2 3 4 5 6 7 |
| 8 (array 2) | array 2 finished | `[]` | 1 2 3 4 5 6 7 8 |

```python
import heapq

lists = [[1, 4, 7], [2, 5], [3, 6, 8]]
h = [(lst[0], i, 0) for i, lst in enumerate(lists)]    # (value, which list, position)
heapq.heapify(h)
out = []
while h:
    val, i, j = heapq.heappop(h)
    out.append(val)
    if j + 1 < len(lists[i]):
        heapq.heappush(h, (lists[i][j + 1], i, j + 1))
print(*out)
print(*heapq.merge(*lists))          # built in
```

Output:

```text
1 2 3 4 5 6 7 8
1 2 3 4 5 6 7 8
```

## Problem 4: k closest points to the origin

```python
import heapq

points = [(1, 3), (-2, 2), (5, 8), (0, 1)]
k = 2
print(heapq.nsmallest(k, points, key=lambda p: p[0] ** 2 + p[1] ** 2))
```

Output:

```text
[(0, 1), (-2, 2)]
```

## Problem 5: running median (two heaps)
Keep the smaller half in a **max-heap** (`low`, stored negated) and the bigger half in a **min-heap** (`high`). The median is at the tops.

```python
import heapq

low, high = [], []
medians = []
for x in [5, 15, 1, 3, 8]:
    heapq.heappush(low, -x)
    heapq.heappush(high, -heapq.heappop(low))     # move low's biggest to high
    if len(high) > len(low):
        heapq.heappush(low, -heapq.heappop(high)) # keep low the same size or one bigger
    if len(low) > len(high):
        medians.append(-low[0])
    else:
        medians.append((-low[0] + high[0]) / 2)
print(medians)
```

Output:

```text
[5, 10.0, 5, 4.0, 5]
```

## Problem 6: connect ropes with minimum cost
Always join the two **shortest** ropes (greedy with a heap).

```python
import heapq

ropes = [4, 3, 2, 6]
heapq.heapify(ropes)
cost = 0
while len(ropes) > 1:
    a = heapq.heappop(ropes)
    b = heapq.heappop(ropes)
    cost += a + b
    heapq.heappush(ropes, a + b)
print(cost)
```

Output:

```text
29
```

## Try yourself
1. Sort a nearly sorted list where each item is at most k places away.
2. Task scheduler: the least time to run tasks with a cooldown n.
3. Reorganise a string so no two neighbours are equal (max-heap of counts).

<!-- practice-link -->
**Next:** [Heap and Top K: practice questions](10_heap_top_k_practice.md), 13 LeetCode problems by level (Infosys/Accenture, Zoho, Google/Amazon).
