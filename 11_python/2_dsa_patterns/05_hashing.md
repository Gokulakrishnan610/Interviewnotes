# 05 – Hashing (set, dict, Counter)

**Idea:** a `set` or `dict` answers "have I seen this?" or "how many times?" in **O(1)** on average. Trade a little memory for a lot of speed.

| Python tool | Use it for |
|---|---|
| `set()` | seen before? duplicates? |
| `dict` | value → index, key → count, key → group |
| `Counter(x)` | frequencies in one line |
| `defaultdict(list)` | grouping without `if key not in d` |

## Problem 1: two sum (unsorted, return the indexes)

**How it works, step by step**

`a = [2, 7, 11, 15]`, target 26:

```steps
2 7 11 15 :: i=0 :: Need 26 − 2 = 24. Seen {}: not there. Store 2→0. :: dim=1..3
2 7 11 15 :: i=1 :: Need 26 − 7 = 19. Seen {2→0}: not there. Store 7→1. :: dim=2..3
2 7 11 15 :: i=2 :: Need 26 − 11 = 15. Seen {2→0, 7→1}: not there. Store 11→2. :: dim=3..3
2 7 11 15 :: i=3 :: Need 26 − 15 = 11. Seen {2→0, 7→1, 11→2} has 11 at index 2 → print **2 3** :: g=2,3
```

```python
a = list(map(int, input().split()))
target = int(input())
seen = {}                            # value -> index
for i, x in enumerate(a):
    need = target - x
    if need in seen:
        print(seen[need], i)
        break
    seen[x] = i
```

Input:

```input
2 7 11 15
26
```

Output:

```text
2 3
```

## Problem 2: group anagrams

**How it works, step by step**

```mermaid
flowchart LR
    eat --> K1["sorted key: aet"]
    tea --> K1
    ate --> K1
    tan --> K2["sorted key: ant"]
    nat --> K2
    bat --> K3["sorted key: abt"]
    K1 --> G1["eat, tea, ate"]:::ok
    K2 --> G2["tan, nat"]:::ok
    K3 --> G3["bat"]:::ok
classDef ok fill:#2e7d32,color:#fff,stroke:#1b5e20
```

Every word is sorted to make its key; words with the same key land in the same list.

```python
from collections import defaultdict

words = input().split()
groups = defaultdict(list)
for w in words:
    groups["".join(sorted(w))].append(w)      # the sorted letters are the key
for g in groups.values():
    print(g)
```

Input:

```input
eat tea tan ate nat bat
```

Output:

```text
['eat', 'tea', 'ate']
['tan', 'nat']
['bat']
```

## Problem 3: longest run of consecutive numbers (any order)
Put everything in a set. Start counting **only** from numbers that have no `x − 1`, so each run is counted once: O(n).

**How it works, step by step**

```mermaid
flowchart LR
    n1((1)):::ok --> n2((2)) --> n3((3)) --> n4((4))
    n100((100)):::ok
    n200((200)):::ok
classDef ok fill:#2e7d32,color:#fff,stroke:#1b5e20
```

Green numbers have no `x − 1` in the set, so a run starts there. Only those start counting, so every number is visited a small number of times.

| x | Is x − 1 in the set? | Run counted | Length | Best |
|---|---|---|---|---|
| 1 | 0 missing → start | 1 → 2 → 3 → 4 | 4 | 4 |
| 2 | 1 present → skip |  |  | 4 |
| 3 | 2 present → skip |  |  | 4 |
| 4 | 3 present → skip |  |  | 4 |
| 100 | 99 missing → start | 100 | 1 | 4 |
| 200 | 199 missing → start | 200 | 1 | 4 |

The table shows the numbers in sorted order to make it easy to read; the set visits them in any order and the answer is the same.

```python
a = list(map(int, input().split()))
s = set(a)
best = 0
for x in s:
    if x - 1 not in s:                 # x starts a run
        length = 1
        while x + length in s:
            length += 1
        best = max(best, length)
print(best)
```

Input:

```input
100 4 200 1 3 2
```

Output:

```text
4
```

## Problem 4: majority element (more than n/2 times) without extra space
**Boyer-Moore voting:** a candidate gains a vote for each equal number and loses one for each different number. The majority survives.

**How it works, step by step**

`a = [2, 2, 1, 1, 1, 2, 2]`:

```steps
2 2 1 1 1 2 2 :: i=0 :: votes 0, so 2 becomes the candidate. 2 is the candidate: votes +1 → candidate 2, votes 1 :: dim=1..6
2 2 1 1 1 2 2 :: i=1 :: 2 is the candidate: votes +1 → candidate 2, votes 2 :: dim=2..6
2 2 1 1 1 2 2 :: i=2 :: 1 is not the candidate: votes −1 → candidate 2, votes 1 :: dim=3..6
2 2 1 1 1 2 2 :: i=3 :: 1 is not the candidate: votes −1 → candidate 2, votes 0 :: dim=4..6
2 2 1 1 1 2 2 :: i=4 :: votes 0, so 1 becomes the candidate. 1 is the candidate: votes +1 → candidate 1, votes 1 :: dim=5..6
2 2 1 1 1 2 2 :: i=5 :: 2 is not the candidate: votes −1 → candidate 1, votes 0 :: dim=6..6
2 2 1 1 1 2 2 :: i=6 :: votes 0, so 2 becomes the candidate. 2 is the candidate: votes +1 → candidate 2, votes 1
```

```python
a = list(map(int, input().split()))
cand, votes = None, 0
for x in a:
    if votes == 0:
        cand = x
    votes += 1 if x == cand else -1
print(cand)

from collections import Counter
print(Counter(a).most_common(1)[0][0])     # the hashing way: O(n) extra space
```

Input:

```input
2 2 1 1 1 2 2
```

Output:

```text
2
2
```

## Problem 5: first non-repeating character and top-k frequent words

```python
from collections import Counter

s = input().strip()
c = Counter(s)
print(next((ch for ch in s if c[ch] == 1), "_"))
words = input().split()
k = int(input())
wc = Counter(words)
print(sorted(wc, key=lambda w: (-wc[w], w))[:k])    # most frequent, ties alphabetical
```

Input:

```input
loveleetcode
zoho is great zoho is hiring zoho
2
```

Output:

```text
v
['zoho', 'is']
```

## Problem 6: subarray with sum 0 exists? / isomorphic strings

```python
a = [4, 2, -3, 1, 6]
seen = {0}
running = 0
found = False
for x in a:
    running += x
    if running in seen:               # the same running sum twice: the part between sums to 0
        found = True
        break
    seen.add(running)
print(found)

def isomorphic(s, t):                 # "egg" ~ "add": a consistent 1-to-1 mapping
    return len(set(s)) == len(set(t)) == len(set(zip(s, t)))
print(isomorphic("egg", "add"), isomorphic("foo", "bar"))
```

Output:

```text
True
True False
```

## How a hash table works (interview question)
1. `hash(key)` turns the key into a number.
2. That number picks a **slot** in an internal array.
3. Two keys in the same slot is a **collision**; Python's dict resolves it by **open addressing** (probing other slots).
4. When the table gets about 2/3 full, it **resizes** and re-inserts everything, so lookups stay O(1) on average.
5. Keys must be **hashable** (immutable): `str`, `int`, `tuple`; not `list` or `dict`.

## Try yourself
1. Find all pairs with a given difference k.
2. Check whether two strings are anagrams with one `Counter` comparison.
3. Longest substring with all distinct characters (combine with [sliding window](03_sliding_window.md)).

<!-- practice-link -->
**Next:** [Hashing: practice questions](05_hashing_practice.md), 15 LeetCode problems by level (Infosys/Accenture, Zoho, Google/Amazon).
