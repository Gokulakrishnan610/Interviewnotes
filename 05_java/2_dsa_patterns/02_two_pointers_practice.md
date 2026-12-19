# 02 – Two Pointers: Practice Questions

You finished [Two Pointers](02_two_pointers.md). Now solve these **16 problems** (7 Easy, 8 Medium, 1 Hard). Each name opens the problem on LeetCode, where you can choose Java or Python.

- ★ = in the **NeetCode 150** list. Search the name on [neetcode.io/practice](https://neetcode.io/practice) for a video solution.
- **Hint**: cover it, try for 20 minutes first, then read it.

> The levels group problems by the difficulty each kind of company usually asks, based on public interview experiences. They are not official company question lists.

## Level 1 – Service companies
Infosys, Accenture, TCS, Wipro, Cognizant. Easy problems that test the basic idea.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 1 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) ★ | Easy | l from the left, r from the right; skip non-letters |
| 2 | [Move Zeroes](https://leetcode.com/problems/move-zeroes/) | Easy | slow marks where the next non-zero goes |
| 3 | [Reverse String](https://leetcode.com/problems/reverse-string/) | Easy | swap s[l], s[r] and move both inwards |
| 4 | [Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/) | Easy | fill from the back with three pointers |
| 5 | [Squares of a Sorted Array](https://leetcode.com/problems/squares-of-a-sorted-array/) | Easy | the biggest square is at one of the two ends |
| 6 | [Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) | Easy | slow / fast, exactly like Problem 2 |

## Level 2 – Zoho level
Zoho, Freshworks and similar. Easy to medium, more array, string and matrix work.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 7 | [Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) ★ | Medium | sum too small: l += 1; too big: r -= 1 |
| 8 | [Sort Colors](https://leetcode.com/problems/sort-colors/) | Medium | Dutch flag: lo, mid, hi |
| 9 | [Reverse Vowels of a String](https://leetcode.com/problems/reverse-vowels-of-a-string/) | Easy | move l and r until both are vowels, then swap |
| 10 | [Rotate Array](https://leetcode.com/problems/rotate-array/) | Medium | reverse all, then reverse the two parts |

## Level 3 – Product companies
Google, Amazon, Microsoft and similar. Medium and hard, the NeetCode 150 style.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 11 | [3Sum](https://leetcode.com/problems/3sum/) ★ | Medium | sort, fix i, two pointers on the rest, skip duplicates |
| 12 | [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) ★ | Medium | always move the shorter wall |
| 13 | [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) ★ | Hard | move the side with the smaller max height |
| 14 | [3Sum Closest](https://leetcode.com/problems/3sum-closest/) | Medium | like 3Sum, keep the closest sum |
| 15 | [4Sum](https://leetcode.com/problems/4sum/) | Medium | two loops + two pointers |
| 16 | [Boats to Save People](https://leetcode.com/problems/boats-to-save-people/) | Medium | sort; pair the heaviest with the lightest if they fit |

## How to practise
1. Say the brute force and its Big-O first.
2. Find the clue that points to two pointers, then write the better solution.
3. Dry-run it on the example before you submit.
4. Mark the ones you couldn't solve and solve them again after 3 days.
