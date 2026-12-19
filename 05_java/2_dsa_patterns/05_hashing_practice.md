# 05 – Hashing: Practice Questions

You finished [Hashing](05_hashing.md). Now solve these **15 problems** (10 Easy, 5 Medium). Each name opens the problem on LeetCode, where you can choose Java or Python.

- ★ = in the **NeetCode 150** list. Search the name on [neetcode.io/practice](https://neetcode.io/practice) for a video solution.
- **Hint**: cover it, try for 20 minutes first, then read it.

> The levels group problems by the difficulty each kind of company usually asks, based on public interview experiences. They are not official company question lists.

## Level 1 – Service companies
Infosys, Accenture, TCS, Wipro, Cognizant. Easy problems that test the basic idea.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 1 | [Two Sum](https://leetcode.com/problems/two-sum/) ★ | Easy | dict value -> index; look for target - x |
| 2 | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) ★ | Easy | Counter(s) == Counter(t) |
| 3 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) ★ | Easy | len(set(a)) < len(a) |
| 4 | [First Unique Character in a String](https://leetcode.com/problems/first-unique-character-in-a-string/) | Easy | Counter, then the first with count 1 |
| 5 | [Intersection of Two Arrays](https://leetcode.com/problems/intersection-of-two-arrays/) | Easy | set(a) & set(b) |
| 6 | [Majority Element](https://leetcode.com/problems/majority-element/) | Easy | Boyer-Moore voting, or Counter |

## Level 2 – Zoho level
Zoho, Freshworks and similar. Easy to medium, more array, string and matrix work.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 7 | [Group Anagrams](https://leetcode.com/problems/group-anagrams/) ★ | Medium | key = sorted letters |
| 8 | [Isomorphic Strings](https://leetcode.com/problems/isomorphic-strings/) | Easy | two dicts, or compare len(set(zip(s, t))) |
| 9 | [Word Pattern](https://leetcode.com/problems/word-pattern/) | Easy | same as isomorphic, on words |
| 10 | [Roman to Integer](https://leetcode.com/problems/roman-to-integer/) | Easy | subtract when a smaller value comes before a bigger one |
| 11 | [Happy Number](https://leetcode.com/problems/happy-number/) ★ | Easy | a set of seen numbers detects the loop |

## Level 3 – Product companies
Google, Amazon, Microsoft and similar. Medium and hard, the NeetCode 150 style.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 12 | [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) ★ | Medium | Counter + bucket by count, or a heap |
| 13 | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) ★ | Medium | start counting only where x - 1 is missing |
| 14 | [Valid Sudoku](https://leetcode.com/problems/valid-sudoku/) ★ | Medium | sets for each row, column and box |
| 15 | [Insert Delete GetRandom O(1)](https://leetcode.com/problems/insert-delete-getrandom-o1/) | Medium | list + dict value -> index; swap with last to delete |

## How to practise
1. Say the brute force and its Big-O first.
2. Find the clue that points to hashing, then write the better solution.
3. Dry-run it on the example before you submit.
4. Mark the ones you couldn't solve and solve them again after 3 days.
