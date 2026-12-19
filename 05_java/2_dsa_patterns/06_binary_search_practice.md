# 06 – Binary Search: Practice Questions

You finished [Binary Search](06_binary_search.md). Now solve these **15 problems** (4 Easy, 9 Medium, 2 Hard). Each name opens the problem on LeetCode, where you can choose Java or Python.

- ★ = in the **NeetCode 150** list. Search the name on [neetcode.io/practice](https://neetcode.io/practice) for a video solution.
- **Hint**: cover it, try for 20 minutes first, then read it.

> The levels group problems by the difficulty each kind of company usually asks, based on public interview experiences. They are not official company question lists.

## Level 1 – Service companies
Infosys, Accenture, TCS, Wipro, Cognizant. Easy problems that test the basic idea.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 1 | [Binary Search](https://leetcode.com/problems/binary-search/) ★ | Easy | lo <= hi, mid = (lo + hi) // 2 |
| 2 | [Search Insert Position](https://leetcode.com/problems/search-insert-position/) | Easy | bisect_left |
| 3 | [Sqrt(x)](https://leetcode.com/problems/sqrtx/) | Easy | the largest mid with mid * mid <= x |
| 4 | [First Bad Version](https://leetcode.com/problems/first-bad-version/) | Easy | find the first True |

## Level 2 – Zoho level
Zoho, Freshworks and similar. Easy to medium, more array, string and matrix work.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 5 | [Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/) | Medium | two searches: keep going left / right |
| 6 | [Find Peak Element](https://leetcode.com/problems/find-peak-element/) | Medium | go towards the bigger neighbour |
| 7 | [Single Element in a Sorted Array](https://leetcode.com/problems/single-element-in-a-sorted-array/) | Medium | look at the pair index parity |

## Level 3 – Product companies
Google, Amazon, Microsoft and similar. Medium and hard, the NeetCode 150 style.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 8 | [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) ★ | Medium | one half is always sorted |
| 9 | [Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) ★ | Medium | compare a[mid] with a[hi] |
| 10 | [Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/) ★ | Medium | binary search on the speed |
| 11 | [Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/) ★ | Medium | treat it as one sorted list: r, c = divmod(mid, cols) |
| 12 | [Capacity To Ship Packages Within D Days](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/) | Medium | search on capacity; count days greedily |
| 13 | [Time Based Key-Value Store](https://leetcode.com/problems/time-based-key-value-store/) ★ | Medium | bisect on timestamps for each key |
| 14 | [Split Array Largest Sum](https://leetcode.com/problems/split-array-largest-sum/) | Hard | search on the largest allowed sum |
| 15 | [Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/) ★ | Hard | binary search the cut in the shorter list |

## How to practise
1. Say the brute force and its Big-O first.
2. Find the clue that points to binary search, then write the better solution.
3. Dry-run it on the example before you submit.
4. Mark the ones you couldn't solve and solve them again after 3 days.
