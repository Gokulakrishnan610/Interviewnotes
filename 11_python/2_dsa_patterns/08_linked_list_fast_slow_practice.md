# 08 – Linked List and Fast/Slow Pointers: Practice Questions

You finished [Linked List and Fast/Slow Pointers](08_linked_list_fast_slow.md). Now solve these **17 problems** (8 Easy, 8 Medium, 1 Hard). Each name opens the problem on LeetCode, where you can choose Java or Python.

- ★ = in the **NeetCode 150** list. Search the name on [neetcode.io/practice](https://neetcode.io/practice) for a video solution.
- **Hint**: cover it, try for 20 minutes first, then read it.

> The levels group problems by the difficulty each kind of company usually asks, based on public interview experiences. They are not official company question lists.

## Level 1 – Service companies
Infosys, Accenture, TCS, Wipro, Cognizant. Easy problems that test the basic idea.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 1 | [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) ★ | Easy | prev, cur, nxt |
| 2 | [Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) ★ | Easy | dummy head + tail |
| 3 | [Middle of the Linked List](https://leetcode.com/problems/middle-of-the-linked-list/) | Easy | slow 1 step, fast 2 steps |
| 4 | [Remove Linked List Elements](https://leetcode.com/problems/remove-linked-list-elements/) | Easy | dummy head, skip matching nodes |
| 5 | [Delete Node in a Linked List](https://leetcode.com/problems/delete-node-in-a-linked-list/) | Medium | copy the next value, skip the next node |

## Level 2 – Zoho level
Zoho, Freshworks and similar. Easy to medium, more array, string and matrix work.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 6 | [Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) ★ | Easy | fast and slow meet |
| 7 | [Palindrome Linked List](https://leetcode.com/problems/palindrome-linked-list/) | Easy | middle, reverse the second half, compare |
| 8 | [Remove Duplicates from Sorted List](https://leetcode.com/problems/remove-duplicates-from-sorted-list/) | Easy | skip while next has the same value |
| 9 | [Intersection of Two Linked Lists](https://leetcode.com/problems/intersection-of-two-linked-lists/) | Easy | switch heads at the end; they meet |

## Level 3 – Product companies
Google, Amazon, Microsoft and similar. Medium and hard, the NeetCode 150 style.

| # | Problem | Difficulty | Hint |
|---|---|---|---|
| 10 | [Linked List Cycle II](https://leetcode.com/problems/linked-list-cycle-ii/) | Medium | after meeting, move one pointer to head |
| 11 | [Reorder List](https://leetcode.com/problems/reorder-list/) ★ | Medium | middle, reverse second half, merge alternately |
| 12 | [Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) ★ | Medium | fast goes n steps ahead |
| 13 | [Add Two Numbers](https://leetcode.com/problems/add-two-numbers/) ★ | Medium | carry, digit = divmod(sum, 10) |
| 14 | [Copy List with Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer/) ★ | Medium | dict old node -> new node |
| 15 | [LRU Cache](https://leetcode.com/problems/lru-cache/) ★ | Medium | OrderedDict, or dict + doubly linked list |
| 16 | [Reverse Nodes in k-Group](https://leetcode.com/problems/reverse-nodes-in-k-group/) ★ | Hard | reverse k at a time, reconnect |
| 17 | [Find the Duplicate Number](https://leetcode.com/problems/find-the-duplicate-number/) ★ | Medium | values as next pointers: cycle start |

## How to practise
1. Say the brute force and its Big-O first.
2. Find the clue that points to linked list and fast/slow pointers, then write the better solution.
3. Dry-run it on the example before you submit.
4. Mark the ones you couldn't solve and solve them again after 3 days.
