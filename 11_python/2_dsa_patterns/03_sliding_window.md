# 03 – Sliding Window

**Idea:** for "longest / shortest / best **continuous** part", keep a window `[left, right]` and **slide** it, updating the answer as you go, instead of recomputing every subarray. O(n²) or O(n³) becomes O(n).

| Type | Window size | Example |
|---|---|---|
| Fixed | always k | maximum sum of k neighbours |
| Variable | grows on the right, shrinks on the left | longest substring without repeats |

## Problem 1 (fixed): maximum sum of k continuous elements
Don't add k numbers again for every window: **add the new number, subtract the one that left**.

**How it works, step by step**

`a = [2, 1, 5, 1, 3, 2]`, k = 3:

Shaded = the window of 3.

```steps
2 1 5 1 3 2 :: start=0 end=2 :: First window: 2 + 1 + 5 = 8. best = 8 :: win=0..2
2 1 5 1 3 2 :: start=1 end=3 :: Slide: add 1, remove 2 → sum 7. best = 8 :: win=1..3
2 1 5 1 3 2 :: start=2 end=4 :: Slide: add 3, remove 1 → sum 9. best = 9 :: win=2..4 g=4
2 1 5 1 3 2 :: start=3 end=5 :: Slide: add 2, remove 5 → sum 6. best = 9 :: win=3..5
```

```python
a = list(map(int, input().split()))
k = int(input())
window = sum(a[:k])
best = window
for i in range(k, len(a)):
    window += a[i] - a[i - k]      # add the new one, remove the old one
    best = max(best, window)
print(best)
```

Input:

```input
2 1 5 1 3 2
3
```

Output:

```text
9
```

## Template for a variable window

```python
left = 0
for right in range(len(a)):
    # 1. add a[right] to the window
    while window_is_invalid:
        # 2. remove a[left] from the window
        left += 1
    # 3. the window [left, right] is valid: update the answer
```

Each index enters once and leaves once, so the whole thing is O(n) even with the inner `while`.

## Problem 2 (variable): longest substring without repeating characters

**How it works, step by step**

`s = "abcabcbb"`:

Shaded = the current window with no repeated letter.

```steps
a b c a b c b b :: left=0 right=0 :: 'a' is new. Window "a", size 1, best 1. :: win=0..0
a b c a b c b b :: left=0 right=1 :: 'b' is new. Window "ab", size 2, best 2. :: win=0..1
a b c a b c b b :: left=0 right=2 :: 'c' is new. Window "abc", size 3, best 3. :: win=0..2
a b c a b c b b :: left=1 right=3 :: 'a' was already inside: removed 'a' from the left. Window "bca", size 3, best 3. :: win=1..3
a b c a b c b b :: left=2 right=4 :: 'b' was already inside: removed 'b' from the left. Window "cab", size 3, best 3. :: win=2..4
a b c a b c b b :: left=3 right=5 :: 'c' was already inside: removed 'c' from the left. Window "abc", size 3, best 3. :: win=3..5
a b c a b c b b :: left=5 right=6 :: 'b' was already inside: removed 'a', 'b' from the left. Window "cb", size 2, best 3. :: win=5..6
a b c a b c b b :: left=7 right=7 :: 'b' was already inside: removed 'c', 'b' from the left. Window "b", size 1, best 3. :: win=7..7
```

```python
s = input().strip()
window = set()
left = 0
best = 0
for right in range(len(s)):
    while s[right] in window:         # repeat: shrink from the left
        window.remove(s[left])
        left += 1
    window.add(s[right])
    best = max(best, right - left + 1)
print(best)
```

Input:

```input
abcabcbb
```

Output:

```text
3
```

**Faster jump with a dict:** remember the last index of each character and jump `left` straight past it: `left = max(left, last[ch] + 1)`.

## Problem 3: shortest subarray with sum ≥ target (positive numbers)

**How it works, step by step**

`a = [2, 3, 1, 2, 4, 3]`, target 7:

Shaded = the window. Green = the shortest window found (length 2: 4 + 3).

```steps
2 3 1 2 4 3 :: left=0 right=0 :: Add 2: sum 2 < 7, keep growing. :: win=0..0
2 3 1 2 4 3 :: left=0 right=1 :: Add 3: sum 5 < 7, keep growing. :: win=0..1
2 3 1 2 4 3 :: left=0 right=2 :: Add 1: sum 6 < 7, keep growing. :: win=0..2
2 3 1 2 4 3 :: left=0 right=3 :: sum 8 ≥ 7: length 4, best 4. Drop 2 from the left. :: win=0..3
2 3 1 2 4 3 :: left=1 right=4 :: sum 10 ≥ 7: length 4, best 4. Drop 3 from the left. :: win=1..4
2 3 1 2 4 3 :: left=2 right=4 :: sum 7 ≥ 7: length 3, best 3. Drop 1 from the left. :: win=2..4
2 3 1 2 4 3 :: left=3 right=5 :: sum 9 ≥ 7: length 3, best 3. Drop 2 from the left. :: win=3..5
2 3 1 2 4 3 :: left=4 right=5 :: sum 7 ≥ 7: length 2, best 2. Drop 4 from the left. :: win=4..5 g=4..5
```

```python
a = list(map(int, input().split()))
target = int(input())
left = 0
s = 0
best = float("inf")
for right in range(len(a)):
    s += a[right]
    while s >= target:                # valid: record it, then try to shrink
        best = min(best, right - left + 1)
        s -= a[left]
        left += 1
print(best if best != float("inf") else 0)
```

Input:

```input
2 3 1 2 4 3
7
```

Output:

```text
2
```

**Only works for positive numbers:** with negatives, shrinking can make the sum bigger, so use [prefix sums](04_prefix_sum.md) instead.

## Problem 4: longest substring with at most k different characters

**How it works, step by step**

`s = "eceba"`, at most 2 different letters:

Shaded = the window with at most 2 different letters.

```steps
e c e b a :: left=0 right=0 :: Add 'e'. Counts {e=1}, size 1, best 1. :: win=0..0
e c e b a :: left=0 right=1 :: Add 'c'. Counts {e=1, c=1}, size 2, best 2. :: win=0..1
e c e b a :: left=0 right=2 :: Add 'e'. Counts {e=2, c=1}, size 3, best 3. :: win=0..2
e c e b a :: left=2 right=3 :: Add 'b': 3 kinds, so drop 'e', 'c' from the left. Counts {e=1, b=1}, size 2, best 3. :: win=2..3
e c e b a :: left=3 right=4 :: Add 'a': 3 kinds, so drop 'e' from the left. Counts {b=1, a=1}, size 2, best 3. :: win=3..4
```

```python
s = input().strip()
k = int(input())
count = {}
left = 0
best = 0
for right in range(len(s)):
    count[s[right]] = count.get(s[right], 0) + 1
    while len(count) > k:               # too many kinds: shrink
        out = s[left]
        count[out] -= 1
        if count[out] == 0:
            del count[out]
        left += 1
    best = max(best, right - left + 1)
print(best)
```

Input:

```input
eceba
2
```

Output:

```text
3
```

## Problem 5: maximum of every window of size k (deque)
Keep a deque of **indexes** whose values are decreasing. The front is always the window's maximum.

```python
from collections import deque

a = list(map(int, input().split()))
k = int(input())
dq = deque()
out = []
for i in range(len(a)):
    while dq and a[dq[-1]] <= a[i]:      # smaller values can never be the max again
        dq.pop()
    dq.append(i)
    if dq[0] <= i - k:                   # the front left the window
        dq.popleft()
    if i >= k - 1:
        out.append(a[dq[0]])
print(*out)
```

Input:

```input
1 3 -1 -3 5 3 6 7
3
```

Output:

```text
3 3 5 5 6 7
```

## Problem 6: anagrams of a pattern inside a text

```python
from collections import Counter

text = input().strip()
p = input().strip()
need = Counter(p)
window = Counter(text[:len(p)])
found = []
if window == need:
    found.append(0)
for i in range(len(p), len(text)):
    window[text[i]] += 1                       # add the new character
    window[text[i - len(p)]] -= 1              # remove the old one
    if window[text[i - len(p)]] == 0:
        del window[text[i - len(p)]]
    if window == need:
        found.append(i - len(p) + 1)
print(found)
```

Input:

```input
cbaebabacd
abc
```

Output:

```text
[0, 6]
```

## Try yourself
1. Longest run of 1s if you may flip at most k zeros.
2. Count the subarrays of size k with an average ≥ a threshold.
3. Smallest window of a string that contains all characters of another string.

<!-- practice-link -->
**Next:** [Sliding Window: practice questions](03_sliding_window_practice.md), 13 LeetCode problems by level (Infosys/Accenture, Zoho, Google/Amazon).
