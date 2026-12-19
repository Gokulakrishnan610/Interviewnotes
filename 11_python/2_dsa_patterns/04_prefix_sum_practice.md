# 04 – Prefix Sum: Practice Questions

You finished [Prefix Sum](04_prefix_sum.md). Now solve these **12 problems** (5 Easy, 7 Medium). Each name opens the problem on LeetCode, where you can choose Java or Python.

- ★ = in the **NeetCode 150** list. Search the name on [neetcode.io/practice](https://neetcode.io/practice) for a video solution.
- **Hint**: cover it, try for 20 minutes first, then read it.

> The levels group problems by the difficulty each kind of company usually asks, based on public interview experiences. They are not official company question lists.

## Level 1 – Service companies
Infosys, Accenture, TCS, Wipro, Cognizant. Easy problems that test the basic idea.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 1 | [Running Sum of 1d Array](https://leetcode.com/problems/running-sum-of-1d-array/) | Easy | a[i] += a[i - 1] |
| 2 | [Find Pivot Index](https://leetcode.com/problems/find-pivot-index/) | Easy | left sum == total - left - a[i] |
| 3 | [Range Sum Query - Immutable](https://leetcode.com/problems/range-sum-query-immutable/) | Easy | prefix[r + 1] - prefix[l] |
| 4 | [Find the Highest Altitude](https://leetcode.com/problems/find-the-highest-altitude/) | Easy | running sum, keep the max |

## Level 2 – Zoho level
Zoho, Freshworks and similar. Easy to medium, more array, string and matrix work.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 5 | [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) ★ | Medium | left products, then right products |
| 6 | [Left and Right Sum Differences](https://leetcode.com/problems/left-and-right-sum-differences/) | Easy | total - left - a[i] is the right sum |
| 7 | [Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) | Medium | count earlier running sums equal to running - k |

## Level 3 – Product companies
Google, Amazon, Microsoft and similar. Medium and hard, the NeetCode 150 style.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 8 | [Continuous Subarray Sum](https://leetcode.com/problems/continuous-subarray-sum/) | Medium | store running sum % k with its first index |
| 9 | [Subarray Sums Divisible by K](https://leetcode.com/problems/subarray-sums-divisible-by-k/) | Medium | count equal remainders (fix negative %) |
| 10 | [Contiguous Array](https://leetcode.com/problems/contiguous-array/) | Medium | 0 -> -1, longest range with sum 0 |
| 11 | [Range Sum Query 2D - Immutable](https://leetcode.com/problems/range-sum-query-2d-immutable/) | Medium | 2D prefix: add two, subtract the overlap |
| 12 | [Corporate Flight Bookings](https://leetcode.com/problems/corporate-flight-bookings/) | Medium | difference array: +v at l, -v at r + 1 |

## How to practise
1. Say the brute force and its Big-O first.
2. Find the clue that points to prefix sum, then write the better solution.
3. Dry-run it on the example before you submit.
4. Mark the ones you couldn't solve and solve them again after 3 days.
