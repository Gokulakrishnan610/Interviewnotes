# 01 – How to Pick a DSA Pattern

A **DSA pattern** is an idea that solves many problems. Learn about 13 patterns instead of memorising hundreds of answers.

## The method for every problem
1. **Understand.** Repeat the question, then ask about negatives, duplicates, sorted or not, and empty input.
2. **Brute force.** Say it and give its Big-O. You already know how from Core Java.
3. **Find the repeated work.** What is the brute force calculating again and again?
4. **Pick a pattern** that removes the repeated work.
5. **Dry run** on a small example, then on edge cases.

## Clue → pattern table (the most useful page here)

| Clue in the question | Pattern | File |
|---|---|---|
| Sorted array, find a pair, reverse, palindrome | Two pointers | 02 |
| Longest or shortest **continuous** part with a condition | Sliding window | 03 |
| Many range sums, or subarray sum = k | Prefix sum | 04 |
| "Seen before?", count, group, duplicates | Hashing | 05 |
| Sorted, or "minimum value that works" | Binary search | 06 |
| Maximum subarray sum, best so far | Kadane / greedy | 07 |
| Linked list, find the middle, find a cycle | Fast and slow pointers | 08 |
| Matching brackets, next greater element | Stack | 09 |
| Top k, kth largest | Heap | 10 |
| All subsets, permutations, combinations | Backtracking | 11 |
| Hierarchy, levels, depth | Trees, BFS / DFS | 12 |
| Grid, islands, network, shortest steps | Graphs, BFS / DFS | 13 |
| Number of ways, min/max cost, choices overlap | Dynamic programming | 14 |

<!-- how-it-works -->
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
| HashMap: "have I seen target - x?" | O(n) | O(n) |
| Sorted array with two pointers | O(n), after sorting | O(1) |

Say all three in the interview, then write the best one.
