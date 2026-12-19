# 15 – Practice List by Pattern

Solve them in order, in Python. Give yourself 20–30 minutes before looking at an answer. The names are LeetCode titles, so you can search for them there.

| Pattern | Start with | Then | Python tool to practise |
|---|---|---|---|
| Two pointers | Valid Palindrome, Move Zeroes | 3Sum, Container With Most Water | index swaps `a[i], a[j] = a[j], a[i]` |
| Sliding window | Maximum Average Subarray I | Longest Substring Without Repeating Characters, Minimum Window Substring | `set`, `Counter`, `deque` |
| Prefix sum | Find Pivot Index | Subarray Sum Equals K, Product of Array Except Self | `accumulate`, `dict.get` |
| Hashing | Two Sum, Valid Anagram | Group Anagrams, Longest Consecutive Sequence | `defaultdict(list)`, `Counter` |
| Binary search | Binary Search, Search Insert Position | Search in Rotated Sorted Array, Koko Eating Bananas | `bisect_left`, `bisect_right` |
| Kadane, greedy, intervals | Maximum Subarray, Best Time to Buy and Sell Stock | Merge Intervals, Jump Game | `sort(key=lambda x: x[0])` |
| Linked list | Reverse Linked List, Middle of the Linked List | Linked List Cycle II, LRU Cache | `Node` class, dummy head, `OrderedDict` |
| Stack | Valid Parentheses, Min Stack | Daily Temperatures, Largest Rectangle in Histogram | list as a stack |
| Heap | Kth Largest Element in an Array | Top K Frequent Elements, Merge k Sorted Lists | `heapq`, tuples, negation |
| Backtracking | Subsets, Permutations | Combination Sum, N-Queens | `append` / `pop` undo |
| Trees | Maximum Depth of Binary Tree, Invert Binary Tree | Validate Binary Search Tree, Lowest Common Ancestor of a Binary Tree | recursion, `deque` for levels |
| Graphs | Flood Fill, Number of Islands | Course Schedule, Rotting Oranges | `defaultdict(list)`, `deque` |
| DP | Climbing Stairs, House Robber | Coin Change, Longest Common Subsequence | `@cache`, 1D and 2D lists |

## What to write down for each problem
1. Which **clue** pointed to the pattern?
2. Brute-force time vs better time.
3. The mistake you made, in one line.

Solve it again after 3 days without looking. That is what makes it stay.

## Before a Python coding round
- [ ] Can you read every input format on [the input page](../1_core_python/02_input_and_output.md) without looking?
- [ ] Do you print in the exact format asked (`print(*a)`, no extra spaces or prompts)?
- [ ] Do you know `sorted(..., key=lambda ...)`, `Counter`, `defaultdict`, `deque`, `heapq`, `bisect` by heart?
- [ ] Have you solved the [Zoho-style problems](16_zoho_style_problems.md) in under 20 minutes each?
- [ ] For recursion on big inputs, do you remember `sys.setrecursionlimit`?
