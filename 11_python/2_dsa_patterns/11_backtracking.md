# 11 – Backtracking

**Idea:** build the answer **one choice at a time**. After exploring a choice, **undo** it and try the next one. It is a depth-first walk over a tree of choices.

```
def backtrack(state):
    if state is a full answer:
        save a copy
        return
    for choice in choices:
        if choice is allowed:
            make the choice        # cur.append(x)
            backtrack(next state)
            undo the choice        # cur.pop()
```

Use it for "**all** subsets / permutations / combinations / arrangements". The time is exponential, so n is small (usually ≤ 20).

Python shortcut: `itertools.permutations` and `itertools.combinations` (see [collections and itertools](../1_core_python/22_collections_and_useful_modules.md)). Interviewers usually want the recursion, though.

## Problem 1: all subsets
For each item: **take it** or **skip it**.

**How it works, step by step**

```mermaid
flowchart TD
    r["[ ]"] -- "take 1" --> a["[1]"]
    r -- "skip 1" --> b["[ ]"]
    a -- "take 2" --> a1["[1,2]"]
    a -- "skip 2" --> a2["[1]"]
    b -- "take 2" --> b1["[2]"]
    b -- "skip 2" --> b2["[ ]"]
    a1 -- "take 3" --> L1["[1,2,3]"]:::ok
    a1 -- "skip 3" --> L2["[1,2]"]:::ok
    a2 -- "take 3" --> L3["[1,3]"]:::ok
    a2 -- "skip 3" --> L4["[1]"]:::ok
    b1 -- "take 3" --> L5["[2,3]"]:::ok
    b1 -- "skip 3" --> L6["[2]"]:::ok
    b2 -- "take 3" --> L7["[3]"]:::ok
    b2 -- "skip 3" --> L8["[ ]"]:::ok
classDef ok fill:#2e7d32,color:#fff,stroke:#1b5e20
```

Every path from the top to a green leaf is one subset. The program walks the tree left to right, so it prints the leaves in this order. Going back up a level is the **undo** (`cur.pop()`).

```python
a = list(map(int, input().split()))
cur = []

def solve(i):
    if i == len(a):
        print(cur)
        return
    cur.append(a[i])       # take a[i]
    solve(i + 1)
    cur.pop()              # undo
    solve(i + 1)           # skip a[i]

solve(0)
```

Input:

```input
1 2 3
```

Output:

```text
[1, 2, 3]
[1, 2]
[1, 3]
[1]
[2, 3]
[2]
[3]
[]
```

## Problem 2: all permutations of a string
Fix one position at a time: swap each remaining letter into it, recurse, then swap back.

**How it works, step by step**

```mermaid
flowchart TD
    p["abc : fix position 0"] -- "swap 0,0" --> p1["abc : fix position 1"]
    p -- "swap 0,1" --> p2["bac : fix position 1"]
    p -- "swap 0,2" --> p3["cba : fix position 1"]
    p1 -- "swap 1,1" --> q1["abc"]:::ok
    p1 -- "swap 1,2" --> q2["acb"]:::ok
    p2 -- "swap 1,1" --> q3["bac"]:::ok
    p2 -- "swap 1,2" --> q4["bca"]:::ok
    p3 -- "swap 1,1" --> q5["cba"]:::ok
    p3 -- "swap 1,2" --> q6["cab"]:::ok
classDef ok fill:#2e7d32,color:#fff,stroke:#1b5e20
```

Level 1 chooses the first letter, level 2 the second; the last letter is then fixed. After each child the swap is undone, so the next branch starts from the same string.

```python
s = list(input().strip())
out = []

def permute(k):
    if k == len(s):
        out.append("".join(s))
        return
    for i in range(k, len(s)):
        s[k], s[i] = s[i], s[k]      # choose s[i] for position k
        permute(k + 1)
        s[k], s[i] = s[i], s[k]      # undo the swap

permute(0)
print(*out)
```

Input:

```input
abc
```

Output:

```text
abc acb bac bca cba cab
```

**With duplicate letters** (like `aab`), skip a letter already tried at this position: keep a `set` of used letters per level.

## Problem 3: combinations that add up to a target (reuse allowed)
Sort the candidates. A branch only uses numbers from its own index onward, so `[2, 2, 3]` and `[3, 2, 2]` aren't both produced. Stop as soon as a number is bigger than what is still needed.

**How it works, step by step**

```mermaid
flowchart TD
    r["need 7"] -- "+2" --> a["[2] need 5"]
    r -- "+3" --> b["[3] need 4"]
    r -- "+6" --> c["[6] need 1"]:::bad
    r -- "+7" --> d["[7] need 0"]:::ok
    a -- "+2" --> a1["[2,2] need 3"]
    a -- "+3" --> a2["[2,3] need 2"]:::bad
    a1 -- "+2" --> a11["[2,2,2] need 1"]:::bad
    a1 -- "+3" --> a12["[2,2,3] need 0"]:::ok
    b -- "+3" --> b1["[3,3] need 1"]:::bad
classDef ok fill:#2e7d32,color:#fff,stroke:#1b5e20
classDef bad fill:#b71c1c,color:#fff,stroke:#7f0000
```

Green = sum reached 7 (printed). Red = no allowed number is small enough, so that branch stops. Numbers bigger than what is still needed are never tried (`break`: the list is sorted, so every later number is too big too), and a branch only uses numbers from its own position onward, so `[3, 2, 2]` is never made again.

```python
nums = sorted(map(int, input().split()))
target = int(input())
cur = []

def solve(start, need):
    if need == 0:
        print(cur)
        return
    for i in range(start, len(nums)):
        if nums[i] > need:
            break                  # sorted: every later number is too big too
        cur.append(nums[i])
        solve(i, need - nums[i])   # i, not i + 1: the same number may be reused
        cur.pop()

solve(0, target)
```

Input:

```input
2 3 6 7
7
```

Output:

```text
[2, 2, 3]
[7]
```

## Problem 4: N-Queens (n = 4)
Place one queen per row. A column is allowed if no earlier queen shares its **column** or a **diagonal** (same `row − col` or same `row + col`).

**How it works, step by step**

The search, row by row (columns are numbered 0 to 3):

| Row | Column | What happens | Queens so far (column of each row) |
|---|---|---|---|
| 0 | 0 | safe: place queen | 0 |
| 1 | 2 | safe: place queen | 0 2 |
| 2 | – | no safe column: go back up | 0 2 |
| 1 | 2 | dead end below: remove queen, try next column | 0 |
| 1 | 3 | safe: place queen | 0 3 |
| 2 | 1 | safe: place queen | 0 3 1 |
| 3 | – | no safe column: go back up | 0 3 1 |
| 2 | 1 | dead end below: remove queen, try next column | 0 3 |
| 1 | 3 | dead end below: remove queen, try next column | 0 |
| 0 | 0 | dead end below: remove queen, try next column |  |
| 0 | 1 | safe: place queen | 1 |
| 1 | 3 | safe: place queen | 1 3 |
| 2 | 0 | safe: place queen | 1 3 0 |
| 3 | 2 | safe: place queen | 1 3 0 2 |

Final board, queens at columns 1, 3, 0, 2:

|  | col 0 | col 1 | col 2 | col 3 |
|---|---|---|---|---|
| row 0 | · | **Q** | · | · |
| row 1 | · | · | · | **Q** |
| row 2 | **Q** | · | · | · |
| row 3 | · | · | **Q** | · |

```python
n = int(input())
col = [-1] * n            # col[r] = column of the queen in row r
used_col, diag1, diag2 = set(), set(), set()

def place(r):
    if r == n:
        return True
    for c in range(n):
        if c in used_col or (r - c) in diag1 or (r + c) in diag2:
            continue
        col[r] = c
        used_col.add(c); diag1.add(r - c); diag2.add(r + c)
        if place(r + 1):
            return True                         # stop at the first solution
        used_col.remove(c); diag1.remove(r - c); diag2.remove(r + c)   # undo
    return False

if place(0):
    for r in range(n):
        print(" ".join("Q" if col[r] == c else "." for c in range(n)))
```

Input:

```input
4
```

Output:

```text
. Q . .
. . . Q
Q . . .
. . Q .
```

## Problem 5: generate valid brackets and letter combinations of a phone number

```python
def brackets(n):
    out = []
    def go(s, opened, closed):
        if len(s) == 2 * n:
            out.append(s)
            return
        if opened < n:
            go(s + "(", opened + 1, closed)
        if closed < opened:            # only close what is open
            go(s + ")", opened, closed + 1)
    go("", 0, 0)
    return out

keys = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl", "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}
def letters(digits):
    out = []
    def go(i, s):
        if i == len(digits):
            out.append(s)
            return
        for ch in keys[digits[i]]:
            go(i + 1, s + ch)
    if digits:
        go(0, "")
    return out

print(brackets(3))
print(letters("23"))
```

Output:

```text
['((()))', '(()())', '(())()', '()(())', '()()()']
['ad', 'ae', 'af', 'bd', 'be', 'bf', 'cd', 'ce', 'cf']
```

## Problem 6: word search in a grid

```python
grid = [list("ABCE"), list("SFCS"), list("ADEE")]
R, C = len(grid), len(grid[0])

def exists(word):
    def dfs(r, c, i):
        if i == len(word):
            return True
        if not (0 <= r < R and 0 <= c < C) or grid[r][c] != word[i]:
            return False
        saved, grid[r][c] = grid[r][c], "#"          # mark as used
        found = any(dfs(r + dr, c + dc, i + 1) for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        grid[r][c] = saved                           # undo
        return found
    return any(dfs(r, c, 0) for r in range(R) for c in range(C))

print(exists("ABCCED"), exists("SEE"), exists("ABCB"))
```

Output:

```text
True True False
```

## Try yourself
1. All subsets of a list with duplicates, without repeating a subset.
2. Sudoku solver (try 1–9 in each empty cell; undo on failure).
3. Partition a string into palindromes in every possible way.

<!-- practice-link -->
**Next:** [Backtracking: practice questions](11_backtracking_practice.md), 14 LeetCode problems by level (Infosys/Accenture, Zoho, Google/Amazon).
