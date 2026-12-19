# 11 – Backtracking: Practice Questions

You finished [Backtracking](11_backtracking.md). Now solve these **14 problems** (12 Medium, 2 Hard). Each name opens the problem on LeetCode, where you can choose Java or Python.

- ★ = in the **NeetCode 150** list. Search the name on [neetcode.io/practice](https://neetcode.io/practice) for a video solution.
- **Hint**: cover it, try for 20 minutes first, then read it.

> The levels group problems by the difficulty each kind of company usually asks, based on public interview experiences. They are not official company question lists.

## Level 1 – Service companies
Infosys, Accenture, TCS, Wipro, Cognizant. Easy problems that test the basic idea.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 1 | [Subsets](https://leetcode.com/problems/subsets/) ★ | Medium | take or skip each item |
| 2 | [Permutations](https://leetcode.com/problems/permutations/) ★ | Medium | swap into position k, recurse, swap back |
| 3 | [Letter Combinations of a Phone Number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/) ★ | Medium | one level per digit |

## Level 2 – Zoho level
Zoho, Freshworks and similar. Easy to medium, more array, string and matrix work.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 4 | [Combination Sum](https://leetcode.com/problems/combination-sum/) ★ | Medium | reuse allowed: recurse with the same index |
| 5 | [Word Search](https://leetcode.com/problems/word-search/) ★ | Medium | DFS, mark the cell, unmark after |
| 6 | [Generate Parentheses](https://leetcode.com/problems/generate-parentheses/) ★ | Medium | open < n, close < open |
| 7 | [N-Queens](https://leetcode.com/problems/n-queens/) ★ | Hard | sets for columns and both diagonals |

## Level 3 – Product companies
Google, Amazon, Microsoft and similar. Medium and hard, the NeetCode 150 style.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 8 | [Subsets II](https://leetcode.com/problems/subsets-ii/) ★ | Medium | sort; skip equal numbers at the same level |
| 9 | [Combination Sum II](https://leetcode.com/problems/combination-sum-ii/) ★ | Medium | sort; use each once; skip duplicates at the same level |
| 10 | [Permutations II](https://leetcode.com/problems/permutations-ii/) | Medium | a used-set per level |
| 11 | [Palindrome Partitioning](https://leetcode.com/problems/palindrome-partitioning/) ★ | Medium | cut only where the prefix is a palindrome |
| 12 | [Combinations](https://leetcode.com/problems/combinations/) | Medium | choose k from 1..n |
| 13 | [Restore IP Addresses](https://leetcode.com/problems/restore-ip-addresses/) | Medium | 4 parts of 1-3 digits, 0-255, no leading zero |
| 14 | [Sudoku Solver](https://leetcode.com/problems/sudoku-solver/) | Hard | try 1-9 in each empty cell, undo on failure |

## How to practise
1. Say the brute force and its Big-O first.
2. Find the clue that points to backtracking, then write the better solution.
3. Dry-run it on the example before you submit.
4. Mark the ones you couldn't solve and solve them again after 3 days.
