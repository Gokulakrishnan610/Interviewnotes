# 13 – Graphs and Grids

A **graph** has points (**nodes**) joined by lines (**edges**). Maps, networks and grids are all graphs.

```
0 — 1          adjacency list:  0: [1, 2]
|   |                           1: [0, 3]
2 — 3                           2: [0, 3]
                                3: [1, 2]
```

| | BFS | DFS |
|---|---|---|
| Uses | Queue | Recursion or a stack |
| Goes | Level by level | As deep as possible first |
| Best for | **Shortest path** when every step costs the same | Exploring everything, cycles |

Always keep a **visited** array, or you will loop forever. Both take O(V + E), where V = nodes and E = edges.

## Problem 1: BFS and DFS

<!-- how-it-works -->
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


```java
import java.util.ArrayDeque;
import java.util.ArrayList;

public class GraphTraversal {
    static void dfs(ArrayList<ArrayList<Integer>> g, int node, boolean[] visited) {
        visited[node] = true;
        System.out.print(node + " ");
        for (int next : g.get(node)) {
            if (!visited[next]) dfs(g, next, visited);
        }
    }

    static void bfs(ArrayList<ArrayList<Integer>> g, int start) {
        boolean[] visited = new boolean[g.size()];
        ArrayDeque<Integer> queue = new ArrayDeque<>();
        queue.offer(start);
        visited[start] = true;                // mark when adding, not when removing
        while (!queue.isEmpty()) {
            int node = queue.poll();
            System.out.print(node + " ");
            for (int next : g.get(node)) {
                if (!visited[next]) {
                    visited[next] = true;
                    queue.offer(next);
                }
            }
        }
    }

    public static void main(String[] args) {
        int n = 4;
        int[][] edges = {{0, 1}, {0, 2}, {1, 3}, {2, 3}};
        ArrayList<ArrayList<Integer>> g = new ArrayList<>();
        for (int i = 0; i < n; i++) g.add(new ArrayList<>());
        for (int[] e : edges) {
            g.get(e[0]).add(e[1]);
            g.get(e[1]).add(e[0]);            // both directions: undirected graph
        }
        bfs(g, 0);
        System.out.println();
        dfs(g, 0, new boolean[n]);
        System.out.println();
    }
}
```

Output:

```text
0 1 2 3
0 1 3 2
```

## Problem 2: number of islands
Each cell is a node, and its 4 neighbours are its edges. When you find land, count one island and sink all of it.

<!-- how-it-works -->
**How it works, step by step**

The grid, with each island given a letter. The outer loop finds A first, sinks all of A, and so on:

|  | c0 | c1 | c2 | c3 | c4 |
|---|---|---|---|---|---|
| r0 | **A** | **A** | · | · | · |
| r1 | **A** | **A** | · | · | · |
| r2 | · | · | **B** | · | · |
| r3 | · | · | · | **C** | **C** |

```mermaid
flowchart LR
    S["scan cell by cell"] --> L{"land '1'?"}
    L -- no --> S
    L -- yes --> C["count++"] --> K["sink: turn it and all touching land into '0'"] --> S
```

Three times the scan meets new land, so the answer is 3.


```java
public class Islands {
    static void sink(char[][] g, int r, int c) {
        if (r < 0 || c < 0 || r >= g.length || c >= g[0].length || g[r][c] != '1') return;
        g[r][c] = '0';            // also works as "visited"
        sink(g, r + 1, c);
        sink(g, r - 1, c);
        sink(g, r, c + 1);
        sink(g, r, c - 1);
    }

    public static void main(String[] args) {
        char[][] g = {
            "11000".toCharArray(),
            "11000".toCharArray(),
            "00100".toCharArray(),
            "00011".toCharArray()
        };
        int count = 0;
        for (int r = 0; r < g.length; r++) {
            for (int c = 0; c < g[0].length; c++) {
                if (g[r][c] == '1') {
                    count++;
                    sink(g, r, c);
                }
            }
        }
        System.out.println(count);
    }
}
```

Output:

```text
3
```

## Problem 3: shortest path in a maze (BFS)
0 = open, 1 = wall. Go from the top-left to the bottom-right and count the steps.

<!-- how-it-works -->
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


```java
import java.util.ArrayDeque;

public class MazeBfs {
    public static void main(String[] args) {
        int[][] g = {{0, 0, 1}, {1, 0, 0}, {1, 1, 0}};
        int n = g.length;
        int[] dr = {1, -1, 0, 0}, dc = {0, 0, 1, -1};     // down, up, right, left
        ArrayDeque<int[]> queue = new ArrayDeque<>();
        queue.offer(new int[]{0, 0, 0});                  // row, column, steps
        g[0][0] = 1;                                      // visited
        int answer = -1;
        while (!queue.isEmpty()) {
            int[] cur = queue.poll();
            if (cur[0] == n - 1 && cur[1] == n - 1) {
                answer = cur[2];
                break;
            }
            for (int d = 0; d < 4; d++) {
                int r = cur[0] + dr[d], c = cur[1] + dc[d];
                if (r >= 0 && c >= 0 && r < n && c < n && g[r][c] == 0) {
                    g[r][c] = 1;
                    queue.offer(new int[]{r, c, cur[2] + 1});
                }
            }
        }
        System.out.println(answer);
    }
}
```

Output:

```text
4
```

## Problem 4: course schedule (topological sort)
`{1, 0}` means: finish course 0 before course 1. Can all courses be finished?

**Idea:** take courses that need nothing. After taking one, reduce the count for the courses that depend on it. If some are never reached, there is a cycle.

<!-- how-it-works -->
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


```java
import java.util.ArrayDeque;
import java.util.ArrayList;

public class CourseSchedule {
    public static void main(String[] args) {
        int n = 4;
        int[][] pre = {{1, 0}, {2, 0}, {3, 1}, {3, 2}};
        ArrayList<ArrayList<Integer>> g = new ArrayList<>();
        for (int i = 0; i < n; i++) g.add(new ArrayList<>());
        int[] need = new int[n];               // how many courses must come before
        for (int[] p : pre) {
            g.get(p[1]).add(p[0]);
            need[p[0]]++;
        }
        ArrayDeque<Integer> queue = new ArrayDeque<>();
        for (int i = 0; i < n; i++) if (need[i] == 0) queue.offer(i);
        ArrayList<Integer> order = new ArrayList<>();
        while (!queue.isEmpty()) {
            int c = queue.poll();
            order.add(c);
            for (int next : g.get(c)) {
                need[next]--;
                if (need[next] == 0) queue.offer(next);
            }
        }
        System.out.println(order.size() == n ? "Order " + order : "Impossible: cycle");
    }
}
```

Output:

```text
Order [0, 1, 2, 3]
```

When edges have **different costs**, BFS no longer gives the shortest path. Use **Dijkstra's algorithm**, which is BFS with a `PriorityQueue` ordered by distance.

## Try yourself
1. Count the separate groups in a friends network.
2. Rotten oranges: how many minutes until all are rotten? *(BFS from all rotten ones together.)*
3. Flood fill: change the colour of a connected area.
