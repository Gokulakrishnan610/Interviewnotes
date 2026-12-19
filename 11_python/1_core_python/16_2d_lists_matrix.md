# 16 – 2D Lists (Matrix)

A matrix is a **list of rows**, where each row is a list: `g[r][c]` is row r, column c.

```python
g = [[1, 2, 3],
     [4, 5, 6],
     [7, 8, 9]]
rows, cols = len(g), len(g[0])
print(rows, cols, g[1][2], g[-1][-1])
for row in g:
    print(*row)
```

Output:

```text
3 3 6 9
1 2 3
4 5 6
7 8 9
```

**Create:** `[[0] * cols for _ in range(rows)]` (never `[[0] * cols] * rows`, see [lists](13_lists.md)).
**Read:** `r, c = map(int, input().split())` then `g = [list(map(int, input().split())) for _ in range(r)]`.

## 1. Row sums, column sums and diagonals

```python
g = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
n = len(g)
print("rows:", [sum(row) for row in g])
print("cols:", [sum(g[r][c] for r in range(n)) for c in range(n)])
print("cols:", [sum(col) for col in zip(*g)])          # zip(*g) gives the columns
print("main diagonal:", sum(g[i][i] for i in range(n)))
print("other diagonal:", sum(g[i][n - 1 - i] for i in range(n)))
```

Output:

```text
rows: [6, 15, 24]
cols: [12, 15, 18]
cols: [12, 15, 18]
main diagonal: 15
other diagonal: 15
```

## 2. Transpose and rotate 90° clockwise
Rotate clockwise = **transpose, then reverse each row**.

```python
g = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
n = len(g)
t = [[g[r][c] for r in range(n)] for c in range(n)]
print(t)
rot = [row[::-1] for row in t]
print(rot)
print([list(row) for row in zip(*g[::-1])])     # one-line clockwise rotation
print([list(row) for row in zip(*g)][::-1])     # anticlockwise
```

Output:

```text
[[1, 4, 7], [2, 5, 8], [3, 6, 9]]
[[7, 4, 1], [8, 5, 2], [9, 6, 3]]
[[7, 4, 1], [8, 5, 2], [9, 6, 3]]
[[3, 6, 9], [2, 5, 8], [1, 4, 7]]
```

In place, the way interviewers often want it:

```python
g = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
n = len(g)
for i in range(n):
    for j in range(i + 1, n):                 # swap across the diagonal
        g[i][j], g[j][i] = g[j][i], g[i][j]
for row in g:
    row.reverse()
print(g)
```

Output:

```text
[[7, 4, 1], [8, 5, 2], [9, 6, 3]]
```

## 3. Spiral order
Keep four borders and shrink them after each side.

```mermaid
flowchart LR
    A["top row, left → right<br/>top += 1"] --> B["right column, top → bottom<br/>right -= 1"]
    B --> C["bottom row, right → left<br/>bottom -= 1"]
    C --> D["left column, bottom → top<br/>left += 1"]
    D --> A
```

```python
g = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
top, bottom, left, right = 0, len(g) - 1, 0, len(g[0]) - 1
out = []
while top <= bottom and left <= right:
    for c in range(left, right + 1):
        out.append(g[top][c])
    top += 1
    for r in range(top, bottom + 1):
        out.append(g[r][right])
    right -= 1
    if top <= bottom:
        for c in range(right, left - 1, -1):
            out.append(g[bottom][c])
        bottom -= 1
    if left <= right:
        for r in range(bottom, top - 1, -1):
            out.append(g[r][left])
        left += 1
print(*out)
```

Output:

```text
1 2 3 4 8 12 11 10 9 5 6 7
```

## 4. Fill a matrix in spiral order (Zoho favourite)

```python
n = int(input())
g = [[0] * n for _ in range(n)]
top, bottom, left, right = 0, n - 1, 0, n - 1
num = 1
while num <= n * n:
    for c in range(left, right + 1):
        g[top][c] = num; num += 1
    top += 1
    for r in range(top, bottom + 1):
        g[r][right] = num; num += 1
    right -= 1
    for c in range(right, left - 1, -1):
        g[bottom][c] = num; num += 1
    bottom -= 1
    for r in range(bottom, top - 1, -1):
        g[r][left] = num; num += 1
    left += 1
for row in g:
    print(" ".join(f"{x:2d}" for x in row))
```

Input:

```input
4
```

Output:

```text
 1  2  3  4
12 13 14  5
11 16 15  6
10  9  8  7
```

## 5. Matrix multiplication
`C[i][j]` = row i of A times column j of B. A must have as many columns as B has rows.

```python
A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]
n, m, p = len(A), len(B), len(B[0])
C = [[0] * p for _ in range(n)]
for i in range(n):
    for j in range(p):
        for k in range(m):
            C[i][j] += A[i][k] * B[k][j]
print(C)
```

Output:

```text
[[19, 22], [43, 50]]
```

## 6. Search in a row- and column-sorted matrix
Start at the **top-right**: if the value is too big, go left; if too small, go down. O(rows + cols).

```python
g = [[1, 4, 7, 11], [2, 5, 8, 12], [3, 6, 9, 16], [10, 13, 14, 17]]
target = 9
r, c = 0, len(g[0]) - 1
while r < len(g) and c >= 0:
    if g[r][c] == target:
        print("found at", r, c)
        break
    elif g[r][c] > target:
        c -= 1
    else:
        r += 1
else:
    print("not found")
```

Output:

```text
found at 2 2
```

## 7. Neighbours of a cell (for grids and graphs)

```python
g = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
r, c = 1, 0
directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]       # up, down, left, right
for dr, dc in directions:
    nr, nc = r + dr, c + dc
    if 0 <= nr < len(g) and 0 <= nc < len(g[0]):        # stay inside the grid
        print(g[nr][nc], end=" ")
print()
```

Output:

```text
1 7 5
```

## 8. Set row and column to 0 where a 0 appears

```python
g = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
zero_rows = {r for r in range(len(g)) for c in range(len(g[0])) if g[r][c] == 0}
zero_cols = {c for r in range(len(g)) for c in range(len(g[0])) if g[r][c] == 0}
for r in range(len(g)):
    for c in range(len(g[0])):
        if r in zero_rows or c in zero_cols:
            g[r][c] = 0
for row in g:
    print(*row)
```

Output:

```text
1 0 1
0 0 0
1 0 1
```

## Try yourself
1. Print a matrix in zig-zag (snake) order: row 0 left→right, row 1 right→left, …
2. Check whether a matrix is symmetric (equal to its transpose).
3. Print the boundary elements of a matrix.
4. Count the number of 1-islands in a grid (see [graphs](../2_dsa_patterns/13_graphs.md)).
