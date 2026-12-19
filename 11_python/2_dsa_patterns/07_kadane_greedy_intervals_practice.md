# 07 – Kadane, Greedy and Intervals: Practice Questions

You finished [Kadane, Greedy and Intervals](07_kadane_greedy_intervals.md). Now solve these **16 problems** (2 Easy, 13 Medium, 1 Hard). Each name opens the problem on LeetCode, where you can choose Java or Python.

- ★ = in the **NeetCode 150** list. Search the name on [neetcode.io/practice](https://neetcode.io/practice) for a video solution.
- **Hint**: cover it, try for 20 minutes first, then read it.

> The levels group problems by the difficulty each kind of company usually asks, based on public interview experiences. They are not official company question lists.

## Level 1 – Service companies
Infosys, Accenture, TCS, Wipro, Cognizant. Easy problems that test the basic idea.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 1 | [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) ★ | Medium | Kadane: extend or start fresh |
| 2 | [Best Time to Buy and Sell Stock II](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/) | Medium | add every rise |
| 3 | [Assign Cookies](https://leetcode.com/problems/assign-cookies/) | Easy | sort both; give the smallest cookie that works |
| 4 | [Lemonade Change](https://leetcode.com/problems/lemonade-change/) | Easy | give a 10 before three 5s |

## Level 2 – Zoho level
Zoho, Freshworks and similar. Easy to medium, more array, string and matrix work.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 5 | [Merge Intervals](https://leetcode.com/problems/merge-intervals/) ★ | Medium | sort by start, stretch the end |
| 6 | [Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/) ★ | Medium | keep both max and min so far |
| 7 | [Jump Game](https://leetcode.com/problems/jump-game/) ★ | Medium | track the farthest reach |
| 8 | [Largest Number](https://leetcode.com/problems/largest-number/) | Medium | sort with key a + b > b + a |

## Level 3 – Product companies
Google, Amazon, Microsoft and similar. Medium and hard, the NeetCode 150 style.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 9 | [Jump Game II](https://leetcode.com/problems/jump-game-ii/) ★ | Medium | BFS by levels of reach |
| 10 | [Gas Station](https://leetcode.com/problems/gas-station/) ★ | Medium | if the tank goes negative, start after this station |
| 11 | [Insert Interval](https://leetcode.com/problems/insert-interval/) ★ | Medium | add the ones before, merge the overlapping, add the rest |
| 12 | [Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) ★ | Medium | sort by end, keep the earliest-ending |
| 13 | [Partition Labels](https://leetcode.com/problems/partition-labels/) ★ | Medium | last index of each letter |
| 14 | [Hand of Straights](https://leetcode.com/problems/hand-of-straights/) ★ | Medium | Counter + start from the smallest card |
| 15 | [Minimum Number of Arrows to Burst Balloons](https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/) | Medium | sort by end; shoot at the end |
| 16 | [Candy](https://leetcode.com/problems/candy/) | Hard | left pass, then right pass |

## How to practise
1. Say the brute force and its Big-O first.
2. Find the clue that points to kadane, greedy and intervals, then write the better solution.
3. Dry-run it on the example before you submit.
4. Mark the ones you couldn't solve and solve them again after 3 days.
