# 02 – Input and Output for Coding Rounds

In Zoho-style rounds, the program **reads input from the keyboard** (stdin) and **prints the answer**. Reading the input the right way is half the problem. This page covers every input format you will meet.

**Rule 1:** `input()` always returns a **string**, without the newline.
**Rule 2:** always call `.strip()` on text input, to remove stray spaces and `\r` at the ends.
**Rule 3:** convert numbers with `int()` or `map(int, ...)`.

## Every common input format

| The input looks like | Read it with |
|---|---|
| One word or line: `madam` | `s = input().strip()` |
| One number: `5` | `n = int(input())` |
| Two numbers on a line: `3 4` | `a, b = map(int, input().split())` |
| Many numbers on a line: `4 8 15 16` | `a = list(map(int, input().split()))` |
| `n`, then n numbers on the next line | `n = int(input())` then `a = list(map(int, input().split()))` |
| `n`, then one number per line | `a = [int(input()) for _ in range(n)]` |
| Comma separated: `1,2,3` | `a = list(map(int, input().split(",")))` |
| Digits stuck together: `12345` | `d = [int(c) for c in input().strip()]` |
| A matrix: `r c`, then r lines | `g = [list(map(int, input().split())) for _ in range(r)]` |
| A grid of characters | `g = [list(input().strip()) for _ in range(r)]` |
| Unknown number of lines | `import sys` then `lines = sys.stdin.read().split()` |

## 1. One string

```python
s = input().strip()
print("Length:", len(s))
print("Reversed:", s[::-1])
print("Palindrome" if s == s[::-1] else "Not palindrome")
```

Input:

```input
madam
```

Output:

```text
Length: 5
Reversed: madam
Palindrome
```

## 2. Numbers on one line

`input().split()` cuts the line at spaces: `"4 8 15"` → `["4", "8", "15"]`. `map(int, ...)` turns each piece into an int.

```python
a = list(map(int, input().split()))
print(a)
print("sum =", sum(a), "max =", max(a))
```

Input:

```input
4 8 15 16 23 42
```

Output:

```text
[4, 8, 15, 16, 23, 42]
sum = 108 max = 42
```

## 3. n, then n values (one per line)

This is how the `xor.py` style questions give their input.

```python
n = int(input())
a = []
for i in range(n):
    c = int(input())
    a.append(c)
print(a)
```

Input:

```input
4
10
20
30
40
```

Output:

```text
[10, 20, 30, 40]
```

The same, in one line: `a = [int(input()) for _ in range(n)]`.

## 4. A string of digits as a list of numbers

```python
pp = input().strip()
p = [int(ch) for ch in pp]      # same as the loop: for i in pp: p.append(int(i))
print(p, sum(p))
```

Input:

```input
30215
```

Output:

```text
[3, 0, 2, 1, 5] 11
```

## 5. A matrix

```python
r, c = map(int, input().split())
grid = []
for _ in range(r):
    row = list(map(int, input().split()))
    grid.append(row)
print(grid)
print("row sums:", [sum(row) for row in grid])
```

Input:

```input
2 3
1 2 3
4 5 6
```

Output:

```text
[[1, 2, 3], [4, 5, 6]]
row sums: [6, 15]
```

## 6. Read everything at once
When you don't know how many lines come, or the input is very big, read all of it and split it into tokens.

```python
import sys

data = sys.stdin.read().split()   # every word or number in the whole input
n = int(data[0])
nums = list(map(int, data[1:1 + n]))
print(n, nums)
```

Input:

```input
5
3 9
1 7
4
```

Output:

```text
5 [3, 9, 1, 7, 4]
```

Line breaks no longer matter: the numbers can be spread over any number of lines.

## 7. Reading until the input ends

```python
total = 0
while True:
    try:
        line = input()
    except EOFError:              # no more input
        break
    total += int(line)
print(total)
```

Input:

```input
5
10
15
```

Output:

```text
30
```

## Printing answers in the expected format

```python
a = [3, 1, 2]
print(*a)                     # 3 1 2
print(*a, sep=",")            # 3,1,2
print(" ".join(map(str, a)))  # 3 1 2, same as print(*a)
print("".join(["z", "o", "h", "o"]))
for row in [[1, 2], [3, 4]]:  # a matrix, one row per line
    print(*row)
print(f"{2 / 3:.3f}")         # 3 decimal places
```

Output:

```text
3 1 2
3,1,2
3 1 2
zoho
1 2
3 4
0.667
```

## Common mistakes
- **Forgetting `int()`:** `input() + 1` raises `TypeError`, and `"5" * 2` gives `"55"`.
- **`split(" ")` instead of `split()`:** with two spaces, `"1  2".split(" ")` gives `['1', '', '2']`; `split()` handles any amount of whitespace.
- **Printing a list when numbers are expected:** `[1, 2, 3]` is wrong when the answer is `1 2 3`. Use `print(*a)`.
- **Extra text:** printing `"Enter n:"` with `input("Enter n: ")` breaks the automatic checker. Never print prompts in a judged round.
