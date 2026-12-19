# 03 – Sliding Window: Practice Questions

You finished [Sliding Window](03_sliding_window.md). Now solve these **13 problems** (3 Easy, 8 Medium, 2 Hard). Each name opens the problem on LeetCode, where you can choose Java or Python.

- ★ = in the **NeetCode 150** list. Search the name on [neetcode.io/practice](https://neetcode.io/practice) for a video solution.
- **Hint**: cover it, try for 20 minutes first, then read it.

> The levels group problems by the difficulty each kind of company usually asks, based on public interview experiences. They are not official company question lists.

## Level 1 – Service companies
Infosys, Accenture, TCS, Wipro, Cognizant. Easy problems that test the basic idea.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 1 | [Maximum Average Subarray I](https://leetcode.com/problems/maximum-average-subarray-i/) | Easy | fixed window: add the new, subtract the old |
| 2 | [Contains Duplicate II](https://leetcode.com/problems/contains-duplicate-ii/) | Easy | a set holding the last k numbers |
| 3 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) ★ | Easy | track the cheapest day so far |

## Level 2 – Zoho level
Zoho, Freshworks and similar. Easy to medium, more array, string and matrix work.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 4 | [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) ★ | Medium | set + shrink while there's a repeat |
| 5 | [Max Consecutive Ones III](https://leetcode.com/problems/max-consecutive-ones-iii/) | Medium | shrink while zeros in the window > k |
| 6 | [Find All Anagrams in a String](https://leetcode.com/problems/find-all-anagrams-in-a-string/) | Medium | fixed window of Counter, compare with the pattern |
| 7 | [Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/) | Medium | grow until sum >= target, then shrink |

## Level 3 – Product companies
Google, Amazon, Microsoft and similar. Medium and hard, the NeetCode 150 style.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 8 | [Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/) ★ | Medium | window size - max count must be <= k |
| 9 | [Permutation in String](https://leetcode.com/problems/permutation-in-string/) ★ | Medium | fixed window of counts |
| 10 | [Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/) ★ | Hard | count how many needed letters are satisfied |
| 11 | [Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/) ★ | Hard | deque of indexes, values decreasing |
| 12 | [Fruit Into Baskets](https://leetcode.com/problems/fruit-into-baskets/) | Medium | at most 2 kinds: dict of counts |
| 13 | [Subarray Product Less Than K](https://leetcode.com/problems/subarray-product-less-than-k/) | Medium | shrink while product >= k; add right - left + 1 |

## How to practise
1. Say the brute force and its Big-O first.
2. Find the clue that points to sliding window, then write the better solution.
3. Dry-run it on the example before you submit.
4. Mark the ones you couldn't solve and solve them again after 3 days.
