# 10 – Heap and Top K: Practice Questions

You finished [Heap and Top K](10_heap_top_k.md). Now solve these **13 problems** (3 Easy, 7 Medium, 3 Hard). Each name opens the problem on LeetCode, where you can choose Java or Python.

- ★ = in the **NeetCode 150** list. Search the name on [neetcode.io/practice](https://neetcode.io/practice) for a video solution.
- **Hint**: cover it, try for 20 minutes first, then read it.

> The levels group problems by the difficulty each kind of company usually asks, based on public interview experiences. They are not official company question lists.

## Level 1 – Service companies
Infosys, Accenture, TCS, Wipro, Cognizant. Easy problems that test the basic idea.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 1 | [Last Stone Weight](https://leetcode.com/problems/last-stone-weight/) ★ | Easy | max-heap with negative numbers |
| 2 | [Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/) ★ | Easy | min-heap of size k |
| 3 | [Relative Ranks](https://leetcode.com/problems/relative-ranks/) | Easy | sort indexes by score |

## Level 2 – Zoho level
Zoho, Freshworks and similar. Easy to medium, more array, string and matrix work.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 4 | [Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) ★ | Medium | min-heap of size k, or heapq.nlargest |
| 5 | [Sort Characters By Frequency](https://leetcode.com/problems/sort-characters-by-frequency/) | Medium | Counter.most_common |
| 6 | [Top K Frequent Words](https://leetcode.com/problems/top-k-frequent-words/) | Medium | sort by (-count, word) |

## Level 3 – Product companies
Google, Amazon, Microsoft and similar. Medium and hard, the NeetCode 150 style.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 7 | [K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) ★ | Medium | heapq.nsmallest with key x*x + y*y |
| 8 | [Task Scheduler](https://leetcode.com/problems/task-scheduler/) ★ | Medium | max count decides the frame size |
| 9 | [Reorganize String](https://leetcode.com/problems/reorganize-string/) | Medium | max-heap; never take the same letter twice in a row |
| 10 | [Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) ★ | Hard | two heaps: low (max) and high (min) |
| 11 | [Design Twitter](https://leetcode.com/problems/design-twitter/) ★ | Medium | merge recent tweets with a heap |
| 12 | [IPO](https://leetcode.com/problems/ipo/) | Hard | sort by capital; heap of profits you can afford |
| 13 | [Smallest Range Covering Elements from K Lists](https://leetcode.com/problems/smallest-range-covering-elements-from-k-lists/) | Hard | heap of one item per list, track the max |

## How to practise
1. Say the brute force and its Big-O first.
2. Find the clue that points to heap and top k, then write the better solution.
3. Dry-run it on the example before you submit.
4. Mark the ones you couldn't solve and solve them again after 3 days.
