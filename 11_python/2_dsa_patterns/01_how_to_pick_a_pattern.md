# 01 – How to Pick a DSA Pattern

A **DSA pattern** is one idea that solves many problems. Learn about 13 patterns instead of memorising hundreds of answers. Every pattern page shows each problem **step by step** (the array as boxes, with the pointers moving under it), then the Python program with its input and output.

## The method for every problem
1. **Understand.** Repeat the question in your words. Ask: negatives? duplicates? sorted? empty input? how big is n?
2. **Brute force.** Say it and its Big-O. You know how from [Core Python](../1_core_python/15_list_problems.md).
3. **Find the repeated work.** What is the brute force calculating again and again?
4. **Pick a pattern** that removes the repeated work.
5. **Dry run** on a small example, then on edge cases (empty, one item, all equal, negatives).

## Clue → pattern table (the most useful page here)

| Clue in the question | Pattern | Python tools | File |
|---|---|---|---|
| Sorted array, find a pair, reverse, palindrome | Two pointers | indexes `l`, `r` | 02 |
| Longest or shortest **continuous** part with a condition | Sliding window | `set`, `dict`, `deque` | 03 |
| Many range sums, or subarray sum = k | Prefix sum | `itertools.accumulate`, `dict` | 04 |
| "Seen before?", count, group, duplicates | Hashing | `set`, `dict`, `Counter`, `defaultdict` | 05 |
| Sorted, or "minimum value that works" | Binary search | `bisect` | 06 |
| Maximum subarray sum, best so far | Kadane / greedy | `sort(key=...)` | 07 |
| Linked list, find the middle, find a cycle | Fast and slow pointers | a `Node` class | 08 |
| Matching brackets, next greater element | Stack | a `list` | 09 |
| Top k, kth largest, merge sorted lists | Heap | `heapq` | 10 |
| All subsets, permutations, combinations | Backtracking | recursion, `itertools` | 11 |
| Hierarchy, levels, depth | Trees, BFS / DFS | `Node` class, `deque` | 12 |
| Grid, islands, network, shortest steps | Graphs, BFS / DFS | `defaultdict(list)`, `deque` | 13 |
| Number of ways, min/max cost, choices overlap | Dynamic programming | lists, `@cache` | 14 |

## The clue table as a picture

```mermaid
flowchart TD
    Q[Read the problem] --> A{Array or string?}
    Q --> B{Another structure?}
    Q --> C{Asks for every option or a count?}
    A -- "sorted, find a pair" --> TP[02 Two pointers]
    A -- "longest or shortest continuous part" --> SW[03 Sliding window]
    A -- "many range sums, or sum = k" --> PS[04 Prefix sum]
    A -- "seen before, count, group" --> H[05 Hashing]
    A -- "sorted, or smallest value that works" --> BS[06 Binary search]
    A -- "max subarray, best so far" --> K[07 Kadane and greedy]
    B -- "linked list middle or cycle" --> FS[08 Fast and slow]
    B -- "brackets, next greater" --> ST[09 Stack]
    B -- "top k, kth largest" --> HP[10 Heap]
    B -- "hierarchy, levels" --> TR[12 Trees]
    B -- "grid, network, fewest steps" --> GR[13 Graphs]
    C -- "list every subset or order" --> BT[11 Backtracking]
    C -- "number of ways, min or max cost" --> DP[14 Dynamic programming]
```

## How fast must it be?
Python does roughly 10⁷ simple steps a second, a few times slower than Java, so choosing the right Big-O matters even more.

| n up to | Usually fast enough |
|---|---|
| 20 | O(2ⁿ) |
| 500 | O(n³) |
| 5,000 | O(n²) |
| 100,000 | O(n log n) |
| 1,000,000 or more | O(n) or O(log n) |

## Example: one problem, three solutions
**Find two numbers that add up to the target.**

| Way | Time | Extra space |
|---|---|---|
| Two nested loops | O(n²) | O(1) |
| dict: "have I seen target − x?" | O(n) | O(n) |
| Sort, then two pointers | O(n log n) | O(1) |

```python
a = [8, 3, 11, 5, 2]
target = 13
# 1. brute force
for i in range(len(a)):
    for j in range(i + 1, len(a)):
        if a[i] + a[j] == target:
            print("brute:", a[i], a[j])
# 2. hashing
seen = set()
for x in a:
    if target - x in seen:
        print("hash:", target - x, x)
    seen.add(x)
# 3. two pointers on a sorted copy
b = sorted(a)
l, r = 0, len(b) - 1
while l < r:
    s = b[l] + b[r]
    if s == target:
        print("two pointers:", b[l], b[r])
        l += 1
        r -= 1
    elif s < target:
        l += 1
    else:
        r -= 1
```

Output:

```text
brute: 8 5
brute: 11 2
hash: 8 5
hash: 11 2
two pointers: 2 11
two pointers: 5 8
```

Say all three in the interview, then write the best one for the constraints.

## Python speed tips for coding rounds
- Use `set` / `dict` for "is it there?" checks: O(1) instead of a list's O(n).
- Use `collections.deque` for queues; `list.pop(0)` is O(n).
- Build strings with a list and `"".join(...)`, not `+=` in a long loop.
- Read big inputs with `sys.stdin.read().split()`.
- Deep recursion: `sys.setrecursionlimit(10**6)`, or rewrite it as a loop.
- `@functools.cache` turns a recursive function into memoised DP in one line.
