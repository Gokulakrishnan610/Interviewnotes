# 11 – Star and Number Patterns

Patterns test **row and column thinking**. Use the same 3-step method every time:

1. **Rows:** the outer loop, `for i in range(1, n + 1)`.
2. **For each row, write down** how many spaces and how many stars it has. Make a small table.
3. **Find the formula** in terms of `i` and `n`, then print.

Python shortcut: `" " * k + "*" * m` builds a whole row at once, so most patterns need **one** loop.

| Pattern (n = 4) | Spaces in row i | Stars in row i |
|---|---|---|
| Right triangle | 0 | i |
| Left-aligned (right side) triangle | n − i | i |
| Pyramid | n − i | 2i − 1 |
| Inverted pyramid | i − 1 | 2(n − i) + 1 |

## 1. Square, right triangle and its mirror

```python
n = 4
for i in range(n):
    print("* " * n)
print()
for i in range(1, n + 1):
    print("*" * i)
print()
for i in range(1, n + 1):
    print(" " * (n - i) + "*" * i)
```

Output:

```text
* * * *
* * * *
* * * *
* * * *

*
**
***
****

   *
  **
 ***
****
```

## 2. Pyramid and inverted pyramid

| i | spaces n − i | stars 2i − 1 |
|---|---|---|
| 1 | 3 | 1 |
| 2 | 2 | 3 |
| 3 | 1 | 5 |
| 4 | 0 | 7 |

```python
n = 4
for i in range(1, n + 1):
    print(" " * (n - i) + "*" * (2 * i - 1))
for i in range(n - 1, 0, -1):          # the bottom half makes a diamond
    print(" " * (n - i) + "*" * (2 * i - 1))
```

Output:

```text
   *
  ***
 *****
*******
 *****
  ***
   *
```

## 3. Hollow square and hollow pyramid
Print a star only on the **border**: first or last row, first or last column.

```python
n = 5
for i in range(n):
    row = ""
    for j in range(n):
        if i == 0 or i == n - 1 or j == 0 or j == n - 1:
            row += "*"
        else:
            row += " "
    print(row)
print()
for i in range(1, n + 1):
    if i == 1:
        print(" " * (n - 1) + "*")
    elif i == n:
        print("*" * (2 * n - 1))
    else:
        print(" " * (n - i) + "*" + " " * (2 * i - 3) + "*")
```

Output:

```text
*****
*   *
*   *
*   *
*****

    *
   * *
  *   *
 *     *
*********
```

## 4. Number patterns

```python
n = 4
for i in range(1, n + 1):                         # 1 / 1 2 / 1 2 3
    print(*range(1, i + 1))
print()
num = 1
for i in range(1, n + 1):                         # Floyd's triangle
    row = []
    for j in range(i):
        row.append(num)
        num += 1
    print(*row)
print()
for i in range(1, n + 1):                         # palindrome pyramid
    left = "".join(str(k) for k in range(1, i + 1))
    print(" " * (n - i) + left + left[-2::-1])
print()
for i in range(n):                                # 0-1 triangle
    print(*[(i + j + 1) % 2 for j in range(i + 1)])
```

Output:

```text
1
1 2
1 2 3
1 2 3 4

1
2 3
4 5 6
7 8 9 10

   1
  121
 12321
1234321

1
0 1
1 0 1
0 1 0 1
```

`left[-2::-1]` is the left part reversed **without its last character**, so the middle digit isn't repeated.

## 5. Pascal's triangle
Each number is the sum of the two above it.

```python
n = 5
row = [1]
for i in range(n):
    print(" " * (n - i - 1) + " ".join(map(str, row)))
    row = [1] + [row[j] + row[j + 1] for j in range(len(row) - 1)] + [1]
```

Output:

```text
    1
   1 1
  1 2 1
 1 3 3 1
1 4 6 4 1
```

## 6. Alphabet patterns

```python
n = 4
for i in range(n):
    print(" ".join(chr(ord("A") + j) for j in range(i + 1)))
print()
for i in range(n):
    print(chr(ord("A") + i) * (i + 1))
```

Output:

```text
A
A B
A B C
A B C D

A
BB
CCC
DDDD
```

## 7. Butterfly and X

```python
n = 4
for i in list(range(1, n + 1)) + list(range(n - 1, 0, -1)):
    print("*" * i + " " * (2 * (n - i)) + "*" * i)
print()
size = 5
for i in range(size):
    print("".join("*" if j == i or j == size - 1 - i else " " for j in range(size)).rstrip())
```

Output:

```text
*      *
**    **
***  ***
********
***  ***
**    **
*      *

*   *
 * *
  *
 * *
*   *
```

## 8. Zoho classic: print a word in an X shape

```python
s = input().strip()
n = len(s)
for i in range(n):
    row = [" "] * n
    row[i] = s[i]
    row[n - 1 - i] = s[n - 1 - i]
    print("".join(row).rstrip())
```

Input:

```input
PROGRAM
```

Output:

```text
P     M
 R   A
  O R
   G
  O R
 R   A
P     M
```

## Try yourself
1. A hollow diamond.
2. A number pyramid `1`, `2 2`, `3 3 3` centred.
3. A spiral of numbers in an n × n grid (see the 2D lists page).
