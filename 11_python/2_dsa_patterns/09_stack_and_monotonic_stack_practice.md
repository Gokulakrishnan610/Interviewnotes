# 09 – Stack and Monotonic Stack: Practice Questions

You finished [Stack and Monotonic Stack](09_stack_and_monotonic_stack.md). Now solve these **17 problems** (6 Easy, 10 Medium, 1 Hard). Each name opens the problem on LeetCode, where you can choose Java or Python.

- ★ = in the **NeetCode 150** list. Search the name on [neetcode.io/practice](https://neetcode.io/practice) for a video solution.
- **Hint**: cover it, try for 20 minutes first, then read it.

> The levels group problems by the difficulty each kind of company usually asks, based on public interview experiences. They are not official company question lists.

## Level 1 – Service companies
Infosys, Accenture, TCS, Wipro, Cognizant. Easy problems that test the basic idea.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 1 | [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) ★ | Easy | push the expected closer |
| 2 | [Baseball Game](https://leetcode.com/problems/baseball-game/) | Easy | a list as a stack |
| 3 | [Backspace String Compare](https://leetcode.com/problems/backspace-string-compare/) | Easy | build both with a stack |
| 4 | [Implement Queue using Stacks](https://leetcode.com/problems/implement-queue-using-stacks/) | Easy | in-stack and out-stack |

## Level 2 – Zoho level
Zoho, Freshworks and similar. Easy to medium, more array, string and matrix work.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 5 | [Min Stack](https://leetcode.com/problems/min-stack/) ★ | Medium | a second stack of minimums |
| 6 | [Next Greater Element I](https://leetcode.com/problems/next-greater-element-i/) | Easy | monotonic stack + dict |
| 7 | [Remove All Adjacent Duplicates In String](https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string/) | Easy | pop when the top equals the char |
| 8 | [Decode String](https://leetcode.com/problems/decode-string/) | Medium | push (string so far, count) at '[' |
| 9 | [Simplify Path](https://leetcode.com/problems/simplify-path/) | Medium | split by '/', '..' pops |

## Level 3 – Product companies
Google, Amazon, Microsoft and similar. Medium and hard, the NeetCode 150 style.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 10 | [Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) ★ | Medium | pop two, push the result; int(a / b) |
| 11 | [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) ★ | Medium | stack of indexes still waiting |
| 12 | [Car Fleet](https://leetcode.com/problems/car-fleet/) ★ | Medium | sort by position, compare arrival times |
| 13 | [Basic Calculator II](https://leetcode.com/problems/basic-calculator-ii/) | Medium | push signed numbers; * and / combine with the top |
| 14 | [Online Stock Span](https://leetcode.com/problems/online-stock-span/) | Medium | stack of (price, span) |
| 15 | [Asteroid Collision](https://leetcode.com/problems/asteroid-collision/) | Medium | compare with the top while it moves right |
| 16 | [Remove K Digits](https://leetcode.com/problems/remove-k-digits/) | Medium | increasing stack, pop bigger digits |
| 17 | [Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) ★ | Hard | pop when a smaller bar arrives |

## How to practise
1. Say the brute force and its Big-O first.
2. Find the clue that points to stack and monotonic stack, then write the better solution.
3. Dry-run it on the example before you submit.
4. Mark the ones you couldn't solve and solve them again after 3 days.
