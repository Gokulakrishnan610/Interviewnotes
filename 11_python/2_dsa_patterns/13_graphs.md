# 13 – Graphs and Grids

A **graph** is a set of **nodes** joined by **edges**. Edges can be one-way (directed) or two-way (undirected), with or without weights. A grid is a graph too: each cell is a node joined to its 4 neighbours.

**Store a graph as an adjacency list:** `graph = defaultdict(list)` and `graph[u].append(v)`.

| Algorithm | Uses | Gives |
|---|---|---|
| BFS | a queue (`deque`) | **Shortest path** in steps (unweighted), level by level |
| DFS | recursion or a stack | Reachability, connected parts, cycles, topological order |
| Dijkstra | a heap (`heapq`) | Shortest path with weights ≥ 0 |
| Topological sort | in-degrees + queue | An order that respects "a before b" |

## Problem 1: BFS and DFS

**How it works, step by step**

```mermaid
flowchart LR
    g0((0)) --- g1((1))
    g0 --- g2((2))
    g1 --- g3((3))
    g2 --- g3
```

**BFS from 0** (queue, level by level):

| Take from queue | Add unvisited neighbours | Queue now |
|---|---|---|
| 0 | 1, 2 | `[1, 2]` |
| 1 | 3 | `[2, 3]` |
| 2 | – (already visited) | `[3]` |
| 3 | – (already visited) | (empty) |

**DFS from 0** (go deep first, come back when stuck):

| Call (depth) | Action | Neighbours checked (in order) |
|---|---|---|
| dfs(0) | visit 0 | 1, 2 |
| → dfs(1) | visit 1 | 0 (visited), 3 |
| → → dfs(3) | visit 3 | 1 (visited), 2 |
| → → → dfs(2) | visit 2 | 0 (visited), 3 (visited) |

```python
from collections import defaultdict, deque

n, m = map(int, input().split())
graph = defaultdict(list)
for _ in range(m):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)                  # undirected: both ways

def bfs(start):
    seen = {start}
    q = deque([start])
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in graph[u]:
            if v not in seen:
                seen.add(v)             # mark when adding, so nothing is queued twice
                q.append(v)
    return order

def dfs(u, seen, order):
    seen.add(u)
    order.append(u)
    for v in graph[u]:
        if v not in seen:
            dfs(v, seen, order)
    return order

print(*bfs(0))
print(*dfs(0, set(), []))
```

Input:

```input
4 4
0 1
0 2
1 3
2 3
```

Output:

```text
0 1 2 3
0 1 3 2
```

## Problem 2: number of islands

**How it works, step by step**

The grid, with each island given a letter. The scan meets new land three times (A, then B, then C) and sinks each island completely, so the answer is 3:

|  | c0 | c1 | c2 | c3 | c4 |
|---|---|---|---|---|---|
| r0 | **A** | **A** | · | · | · |
| r1 | **A** | **A** | · | · | · |
| r2 | · | · | **B** | · | · |
| r3 | · | · | · | **C** | **C** |

```python
r, c = map(int, input().split())
grid = [list(input().strip()) for _ in range(r)]

def sink(i, j):
    if i < 0 or j < 0 or i >= r or j >= c or grid[i][j] != "1":
        return
    grid[i][j] = "0"                   # visited: sink it
    sink(i + 1, j); sink(i - 1, j); sink(i, j + 1); sink(i, j - 1)

count = 0
for i in range(r):
    for j in range(c):
        if grid[i][j] == "1":
            count += 1
            sink(i, j)
print(count)
```

Input:

```input
4 5
11000
11000
00100
00011
```

Output:

```text
3
```

For big grids, raise the recursion limit (`sys.setrecursionlimit(10**6)`) or use BFS with a deque.

## Problem 3: shortest path in a maze (BFS)
0 = open, 1 = wall. Find the fewest steps from the top-left to the bottom-right.

**How it works, step by step**

BFS spreads out one step at a time. Each open cell shows the step at which BFS first reaches it:

|  | col 0 | col 1 | col 2 |
|---|---|---|---|
| row 0 | **0** | **1** | wall |
| row 1 | wall | **2** | **3** |
| row 2 | wall | wall | **4** |

```mermaid
flowchart LR
    p00["(0,0) : 0"] --> p01["(0,1) : 1"] --> p11["(1,1) : 2"] --> p12["(1,2) : 3"] --> p22["(2,2) : 4"]:::ok
classDef ok fill:#2e7d32,color:#fff,stroke:#1b5e20
```

Because BFS reaches cells in order of distance, the first time it reaches the exit is the shortest path: 4 steps.

```python
from collections import deque

n = int(input())
maze = [list(map(int, input().split())) for _ in range(n)]
dist = [[-1] * n for _ in range(n)]
dist[0][0] = 0
q = deque([(0, 0)])
while q:
    r, c = q.popleft()
    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < n and 0 <= nc < n and maze[nr][nc] == 0 and dist[nr][nc] == -1:
            dist[nr][nc] = dist[r][c] + 1
            q.append((nr, nc))
print(dist[n - 1][n - 1])
```

Input:

```input
3
0 0 1
1 0 0
1 1 0
```

Output:

```text
4
```

## Problem 4: course schedule (topological sort, Kahn's algorithm)
`[a, b]` means "take b before a". Repeatedly take a course with **no remaining prerequisites**. If some course never becomes free, there is a cycle.

**How it works, step by step**

```mermaid
flowchart LR
    c0((0)) --> c1((1))
    c0 --> c2((2))
    c1 --> c3((3))
    c2 --> c3
```

An arrow `0 → 1` means "0 before 1". `need[i]` counts the arrows coming into i:

| Take course | Reduce the courses that depend on it | Counts | Queue (ready) |
|---|---|---|---|
| (start) |  | need = `[0, 1, 1, 2]` | `[0]` |
| 0 | need[1] → 0 (ready), need[2] → 0 (ready) | need = `[0, 0, 0, 2]` | `[1, 2]` |
| 1 | need[3] → 1 | need = `[0, 0, 0, 1]` | `[2]` |
| 2 | need[3] → 0 (ready) | need = `[0, 0, 0, 0]` | `[3]` |
| 3 | – | need = `[0, 0, 0, 0]` | (empty) |

```python
from collections import defaultdict, deque

n = 4
pre = [[1, 0], [2, 0], [3, 1], [3, 2]]
graph = defaultdict(list)
need = [0] * n                        # number of prerequisites still missing
for a, b in pre:
    graph[b].append(a)
    need[a] += 1
q = deque(i for i in range(n) if need[i] == 0)
order = []
while q:
    u = q.popleft()
    order.append(u)
    for v in graph[u]:
        need[v] -= 1
        if need[v] == 0:
            q.append(v)
print("Order", order if len(order) == n else "impossible: cycle")
```

Output:

```text
Order [0, 1, 2, 3]
```

## Problem 5: Dijkstra's shortest paths (weighted)

```python
import heapq
from collections import defaultdict

edges = [("A", "B", 4), ("A", "C", 1), ("C", "B", 2), ("B", "D", 1), ("C", "D", 5)]
graph = defaultdict(list)
for u, v, w in edges:
    graph[u].append((v, w))
    graph[v].append((u, w))

dist = {"A": 0}
h = [(0, "A")]
while h:
    d, u = heapq.heappop(h)
    if d > dist[u]:
        continue                     # an old, longer entry: skip
    for v, w in graph[u]:
        if d + w < dist.get(v, float("inf")):
            dist[v] = d + w
            heapq.heappush(h, (d + w, v))
print(dict(sorted(dist.items())))
```

Output:

```text
{'A': 0, 'B': 3, 'C': 1, 'D': 4}
```

## Problem 6: connected components with Union-Find

```python
parent = list(range(6))

def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]   # path compression
        x = parent[x]
    return x

def union(a, b):
    ra, rb = find(a), find(b)
    if ra == rb:
        return False                    # already connected: this edge makes a cycle
    parent[ra] = rb
    return True

for a, b in [(0, 1), (1, 2), (3, 4)]:
    union(a, b)
print(len({find(x) for x in range(6)}), find(0) == find(2), find(0) == find(3))
print(union(2, 0))
```

Output:

```text
3 True False
False
```

## Problem 7: rotting oranges (multi-source BFS)

```python
from collections import deque

grid = [[2, 1, 1], [1, 1, 0], [0, 1, 1]]
R, C = len(grid), len(grid[0])
q = deque((r, c) for r in range(R) for c in range(C) if grid[r][c] == 2)
fresh = sum(row.count(1) for row in grid)
minutes = 0
while q and fresh:
    for _ in range(len(q)):              # one minute = one BFS level
        r, c = q.popleft()
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] == 1:
                grid[nr][nc] = 2
                fresh -= 1
                q.append((nr, nc))
    minutes += 1
print(minutes if fresh == 0 else -1)
```

Output:

```text
4
```

## Try yourself
1. Detect a cycle in a directed graph with DFS (colours: white, grey, black).
2. Clone a graph.
3. Word ladder: fewest one-letter changes from `hit` to `cog`.

<!-- practice-link -->
**Next:** [Graphs and Grids: practice questions](13_graphs_practice.md), 19 LeetCode problems by level (Infosys/Accenture, Zoho, Google/Amazon).
