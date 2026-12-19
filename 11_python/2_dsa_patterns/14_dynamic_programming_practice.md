# 14 – Dynamic Programming: Practice Questions

You finished [Dynamic Programming](14_dynamic_programming.md). Now solve these **23 problems** (5 Easy, 16 Medium, 2 Hard). Each name opens the problem on LeetCode, where you can choose Java or Python.

- ★ = in the **NeetCode 150** list. Search the name on [neetcode.io/practice](https://neetcode.io/practice) for a video solution.
- **Hint**: cover it, try for 20 minutes first, then read it.

> The levels group problems by the difficulty each kind of company usually asks, based on public interview experiences. They are not official company question lists.

## Level 1 – Service companies
Infosys, Accenture, TCS, Wipro, Cognizant. Easy problems that test the basic idea.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 1 | [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) ★ | Easy | ways(n) = ways(n - 1) + ways(n - 2) |
| 2 | [Fibonacci Number](https://leetcode.com/problems/fibonacci-number/) | Easy | two variables |
| 3 | [Min Cost Climbing Stairs](https://leetcode.com/problems/min-cost-climbing-stairs/) ★ | Easy | dp[i] = cost[i] + min(dp[i - 1], dp[i - 2]) |
| 4 | [Pascal's Triangle](https://leetcode.com/problems/pascals-triangle/) | Easy | each value = the two above |
| 5 | [N-th Tribonacci Number](https://leetcode.com/problems/n-th-tribonacci-number/) | Easy | three variables |

## Level 2 – Zoho level
Zoho, Freshworks and similar. Easy to medium, more array, string and matrix work.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 6 | [House Robber](https://leetcode.com/problems/house-robber/) ★ | Medium | max(skip, rob + two back) |
| 7 | [Coin Change](https://leetcode.com/problems/coin-change/) ★ | Medium | dp[x] = min(dp[x - c] + 1) |
| 8 | [Unique Paths](https://leetcode.com/problems/unique-paths/) ★ | Medium | dp[i][j] = up + left |
| 9 | [Minimum Path Sum](https://leetcode.com/problems/minimum-path-sum/) | Medium | dp[i][j] = grid + min(up, left) |
| 10 | [Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) ★ | Medium | match: diagonal + 1, else max(up, left) |
| 11 | [Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/) ★ | Medium | expand around every centre |

## Level 3 – Product companies
Google, Amazon, Microsoft and similar. Medium and hard, the NeetCode 150 style.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 12 | [House Robber II](https://leetcode.com/problems/house-robber-ii/) ★ | Medium | run house robber without the first, then without the last |
| 13 | [Coin Change II](https://leetcode.com/problems/coin-change-ii/) ★ | Medium | coins in the outer loop: ways[x] += ways[x - c] |
| 14 | [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) ★ | Medium | O(n^2) dp, or bisect on tails |
| 15 | [Word Break](https://leetcode.com/problems/word-break/) ★ | Medium | dp[i] = some dp[j] and s[j:i] in words |
| 16 | [Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/) ★ | Medium | subset sum to total / 2 |
| 17 | [Decode Ways](https://leetcode.com/problems/decode-ways/) ★ | Medium | one digit and two digits, like stairs |
| 18 | [Palindromic Substrings](https://leetcode.com/problems/palindromic-substrings/) ★ | Medium | count while expanding every centre |
| 19 | [Target Sum](https://leetcode.com/problems/target-sum/) ★ | Medium | dict of reachable sums -> ways |
| 20 | [Edit Distance](https://leetcode.com/problems/edit-distance/) ★ | Medium | 1 + min(insert, delete, replace) |
| 21 | [Interleaving String](https://leetcode.com/problems/interleaving-string/) ★ | Medium | dp[i][j]: first i of s1 and j of s2 make s3[:i + j] |
| 22 | [Burst Balloons](https://leetcode.com/problems/burst-balloons/) ★ | Hard | interval DP: the last balloon to burst |
| 23 | [Regular Expression Matching](https://leetcode.com/problems/regular-expression-matching/) ★ | Hard | dp on (i, j); '*' means zero or more |

## How to practise
1. Say the brute force and its Big-O first.
2. Find the clue that points to dynamic programming, then write the better solution.
3. Dry-run it on the example before you submit.
4. Mark the ones you couldn't solve and solve them again after 3 days.
