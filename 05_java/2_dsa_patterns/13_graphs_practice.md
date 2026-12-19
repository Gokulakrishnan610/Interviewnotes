# 13 – Graphs and Grids: Practice Questions

You finished [Graphs and Grids](13_graphs.md). Now solve these **19 problems** (3 Easy, 14 Medium, 2 Hard). Each name opens the problem on LeetCode, where you can choose Java or Python.

- ★ = in the **NeetCode 150** list. Search the name on [neetcode.io/practice](https://neetcode.io/practice) for a video solution.
- **Hint**: cover it, try for 20 minutes first, then read it.

> The levels group problems by the difficulty each kind of company usually asks, based on public interview experiences. They are not official company question lists.

## Level 1 – Service companies
Infosys, Accenture, TCS, Wipro, Cognizant. Easy problems that test the basic idea.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 1 | [Flood Fill](https://leetcode.com/problems/flood-fill/) | Easy | DFS from the start cell |
| 2 | [Find if Path Exists in Graph](https://leetcode.com/problems/find-if-path-exists-in-graph/) | Easy | BFS or union-find |
| 3 | [Find the Town Judge](https://leetcode.com/problems/find-the-town-judge/) | Easy | in-degree n - 1 and out-degree 0 |

## Level 2 – Zoho level
Zoho, Freshworks and similar. Easy to medium, more array, string and matrix work.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 4 | [Number of Islands](https://leetcode.com/problems/number-of-islands/) ★ | Medium | sink each island with DFS |
| 5 | [Max Area of Island](https://leetcode.com/problems/max-area-of-island/) ★ | Medium | DFS returns the size |
| 6 | [Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) ★ | Medium | multi-source BFS by minutes |
| 7 | [Shortest Path in Binary Matrix](https://leetcode.com/problems/shortest-path-in-binary-matrix/) | Medium | BFS with 8 directions |
| 8 | [Number of Provinces](https://leetcode.com/problems/number-of-provinces/) | Medium | DFS on the adjacency matrix |

## Level 3 – Product companies
Google, Amazon, Microsoft and similar. Medium and hard, the NeetCode 150 style.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 9 | [Surrounded Regions](https://leetcode.com/problems/surrounded-regions/) ★ | Medium | mark O's connected to the border first |
| 10 | [Course Schedule](https://leetcode.com/problems/course-schedule/) ★ | Medium | Kahn's algorithm: is every course taken? |
| 11 | [Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) ★ | Medium | Kahn's order |
| 12 | [Clone Graph](https://leetcode.com/problems/clone-graph/) ★ | Medium | dict old -> new + DFS |
| 13 | [Pacific Atlantic Water Flow](https://leetcode.com/problems/pacific-atlantic-water-flow/) ★ | Medium | BFS from each ocean, uphill |
| 14 | [Redundant Connection](https://leetcode.com/problems/redundant-connection/) ★ | Medium | union-find: the edge joining an already-joined pair |
| 15 | [Word Ladder](https://leetcode.com/problems/word-ladder/) ★ | Hard | BFS over words; patterns like h*t |
| 16 | [Network Delay Time](https://leetcode.com/problems/network-delay-time/) ★ | Medium | Dijkstra |
| 17 | [Cheapest Flights Within K Stops](https://leetcode.com/problems/cheapest-flights-within-k-stops/) ★ | Medium | Bellman-Ford for k + 1 rounds |
| 18 | [Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points/) ★ | Medium | Prim with a heap |
| 19 | [Swim in Rising Water](https://leetcode.com/problems/swim-in-rising-water/) ★ | Hard | Dijkstra on the max height |

## How to practise
1. Say the brute force and its Big-O first.
2. Find the clue that points to graphs and grids, then write the better solution.
3. Dry-run it on the example before you submit.
4. Mark the ones you couldn't solve and solve them again after 3 days.
