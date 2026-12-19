# 12 – Trees: Practice Questions

You finished [Trees](12_trees.md). Now solve these **21 problems** (10 Easy, 9 Medium, 2 Hard). Each name opens the problem on LeetCode, where you can choose Java or Python.

- ★ = in the **NeetCode 150** list. Search the name on [neetcode.io/practice](https://neetcode.io/practice) for a video solution.
- **Hint**: cover it, try for 20 minutes first, then read it.

> The levels group problems by the difficulty each kind of company usually asks, based on public interview experiences. They are not official company question lists.

## Level 1 – Service companies
Infosys, Accenture, TCS, Wipro, Cognizant. Easy problems that test the basic idea.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 1 | [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) ★ | Easy | 1 + max(left, right) |
| 2 | [Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/) ★ | Easy | swap children, recurse |
| 3 | [Same Tree](https://leetcode.com/problems/same-tree/) ★ | Easy | both None, or equal values and same children |
| 4 | [Binary Tree Inorder Traversal](https://leetcode.com/problems/binary-tree-inorder-traversal/) | Easy | left, node, right |
| 5 | [Symmetric Tree](https://leetcode.com/problems/symmetric-tree/) | Easy | compare left.left with right.right |
| 6 | [Path Sum](https://leetcode.com/problems/path-sum/) | Easy | subtract the value going down |

## Level 2 – Zoho level
Zoho, Freshworks and similar. Easy to medium, more array, string and matrix work.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 7 | [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) ★ | Medium | deque, loop len(q) times per level |
| 8 | [Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/) ★ | Medium | the last node of each level |
| 9 | [Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) ★ | Easy | best = max(best, left + right) at every node |
| 10 | [Balanced Binary Tree](https://leetcode.com/problems/balanced-binary-tree/) ★ | Easy | return -1 for unbalanced |
| 11 | [Search in a Binary Search Tree](https://leetcode.com/problems/search-in-a-binary-search-tree/) | Easy | go left or right by value |
| 12 | [Binary Tree Zigzag Level Order Traversal](https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal/) | Medium | reverse every other level |

## Level 3 – Product companies
Google, Amazon, Microsoft and similar. Medium and hard, the NeetCode 150 style.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 13 | [Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/) ★ | Medium | pass (low, high) limits down |
| 14 | [Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) | Medium | found on both sides: this node |
| 15 | [Lowest Common Ancestor of a Binary Search Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/) ★ | Medium | split point by value |
| 16 | [Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) ★ | Medium | inorder, stop at k |
| 17 | [Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) ★ | Medium | preorder gives root; inorder splits |
| 18 | [Count Good Nodes in Binary Tree](https://leetcode.com/problems/count-good-nodes-in-binary-tree/) ★ | Medium | pass the max so far down |
| 19 | [Subtree of Another Tree](https://leetcode.com/problems/subtree-of-another-tree/) ★ | Easy | same-tree check at every node |
| 20 | [Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) ★ | Hard | return the best single branch; update with both |
| 21 | [Serialize and Deserialize Binary Tree](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/) ★ | Hard | preorder with 'N' for empty |

## How to practise
1. Say the brute force and its Big-O first.
2. Find the clue that points to trees, then write the better solution.
3. Dry-run it on the example before you submit.
4. Mark the ones you couldn't solve and solve them again after 3 days.
