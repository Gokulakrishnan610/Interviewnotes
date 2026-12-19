# 08 – Linked List and Fast/Slow Pointers

All the basics (Node class, insert, delete, doubly and circular lists) are on the [Core Python linked list page](../1_core_python/25_linked_list.md). This page covers the interview patterns.

**Fast and slow pointers:** `slow` moves 1 step, `fast` moves 2.
- When `fast` reaches the end, `slow` is in the **middle**.
- If there is a **cycle**, `fast` laps `slow` and they **meet**.

**Dummy head:** start a new list with a fake node `dummy = Node(0)`, so adding the first real node needs no special case. Return `dummy.next`.

```python
class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next
```

## Problem 1: build, print and reverse a list

**How it works, step by step**

Before:

```mermaid
flowchart LR
    h([head]) --> a1((1)) --> a2((2)) --> a3((3)) --> a4((4)) --> n([None])
```

After `reverse`:

```mermaid
flowchart LR
    h([new head]) --> b4((4)) --> b3((3)) --> b2((2)) --> b1((1)) --> n([None])
```

Each step turns one arrow around:

| cur | save next | turn the arrow | prev becomes | cur becomes |
|---|---|---|---|---|
| 1 | 2 | 1.next = None | 1 | 2 |
| 2 | 3 | 2.next = 1 | 2 | 3 |
| 3 | 4 | 3.next = 2 | 3 | 4 |
| 4 | None | 4.next = 3 | 4 | None |

```python
class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next

def build(values):
    dummy = Node(0)
    tail = dummy
    for v in values:
        tail.next = Node(v)
        tail = tail.next
    return dummy.next

def show(head):
    out = []
    while head:
        out.append(str(head.data))
        head = head.next
    print(" -> ".join(out + ["None"]))

def reverse(head):
    prev = None
    cur = head
    while cur:
        nxt = cur.next       # 1. remember the rest
        cur.next = prev      # 2. turn the arrow around
        prev = cur           # 3. move both forward
        cur = nxt
    return prev

head = build(map(int, input().split()))
show(head)
head = reverse(head)
show(head)
```

Input:

```input
1 2 3 4
```

Output:

```text
1 -> 2 -> 3 -> 4 -> None
4 -> 3 -> 2 -> 1 -> None
```

## Problem 2: middle node and cycle (fast and slow)

**How it works, step by step**

**Middle.** When `fast` can't move two more steps, `slow` is in the middle:

```mermaid
flowchart LR
    c1((1)) --> c2((2)) --> c3((3)):::ok --> c4((4)) --> c5((5)) --> cn([None])
classDef ok fill:#2e7d32,color:#fff,stroke:#1b5e20
```

| Step | slow | fast |
|---|---|---|
| start | 1 | 1 |
| 1 | 2 | 3 |
| 2 | 3 | 5 |

**Cycle.** After `e.next = b`, node 5 points back to node 2, so the list never ends:

```mermaid
flowchart LR
    d1((1)) --> d2((2)) --> d3((3)) --> d4((4)) --> d5((5)):::bad
    d5 -- "e.next = b" --> d2
classDef bad fill:#b71c1c,color:#fff,stroke:#7f0000
```

| Step | slow (1 step) | fast (2 steps) |  |
|---|---|---|---|
| start | 1 | 1 |  |
| 1 | 2 | 3 |  |
| 2 | 3 | 5 |  |
| 3 | 4 | 3 |  |
| 4 | 5 | 5 | meet: cycle! |

```python
class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next

def middle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow

def meeting_point(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return slow            # they met: there is a cycle
    return None

def cycle_start(head):
    meet = meeting_point(head)
    if meet is None:
        return None
    p = head
    while p is not meet:           # move one from the head, one from the meeting point
        p, meet = p.next, meet.next
    return p

e = Node(5)
d = Node(4, e)
c = Node(3, d)
b = Node(2, c)
a = Node(1, b)
print("middle:", middle(a).data)
e.next = b                         # make a cycle: 5 -> 2
print("meet at:", meeting_point(a).data)
print("cycle starts at:", cycle_start(a).data)
```

Output:

```text
middle: 3
meet at: 5
cycle starts at: 2
```

**Why does the cycle start trick work?** If the head is `x` steps from the cycle start, and they meet `y` steps into the cycle of length `L`, then `x` is a multiple of `L` minus `y`. So walking `x` more steps from the meeting point lands exactly on the cycle start, as does walking `x` from the head.

## Problem 3: merge two sorted lists

**How it works, step by step**

A = 1 → 3 → 5, B = 2 → 4. Blue nodes come from A, orange from B:

```mermaid
flowchart LR
    m1((1)):::a --> m2((2)):::b --> m3((3)):::a --> m4((4)):::b --> m5((5)):::a --> mn([None])
classDef a fill:#1565c0,color:#fff,stroke:#0d47a1
classDef b fill:#ef6c00,color:#fff,stroke:#e65100
```

| A head | B head | Decision | Merged so far |
|---|---|---|---|
| 1 | 2 | 1 ≤ 2: take 1 from A | `[1]` |
| 3 | 2 | 2 < 3: take 2 from B | `[1, 2]` |
| 3 | 4 | 3 ≤ 4: take 3 from A | `[1, 2, 3]` |
| 5 | 4 | 4 < 5: take 4 from B | `[1, 2, 3, 4]` |
| 5 | None | one list empty: attach the rest | `[1, 2, 3, 4, 5]` |

```python
class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next

def build(values):
    dummy = Node(0)
    tail = dummy
    for v in values:
        tail.next = Node(v)
        tail = tail.next
    return dummy.next

def merge(a, b):
    dummy = Node(0)
    tail = dummy
    while a and b:
        if a.data <= b.data:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a or b              # attach whatever is left
    return dummy.next

a = build(map(int, input().split()))
b = build(map(int, input().split()))
cur = merge(a, b)
out = []
while cur:
    out.append(cur.data)
    cur = cur.next
print(out)
```

Input:

```input
1 3 5
2 4
```

Output:

```text
[1, 2, 3, 4, 5]
```

## Problem 4: palindrome linked list in O(1) extra space
Find the middle, reverse the second half, compare the two halves.

```python
class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next

def build(values):
    dummy = Node(0)
    tail = dummy
    for v in values:
        tail.next = Node(v)
        tail = tail.next
    return dummy.next

def is_palindrome(head):
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
    prev = None
    while slow:                      # reverse the second half
        slow.next, prev, slow = prev, slow, slow.next
    left, right = head, prev
    while right:
        if left.data != right.data:
            return False
        left, right = left.next, right.next
    return True

print(is_palindrome(build([1, 2, 3, 2, 1])), is_palindrome(build([1, 2])))
```

Output:

```text
True False
```

## Problem 5: add two numbers (digits stored in reverse)

```python
class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next

def build(values):
    dummy = Node(0)
    tail = dummy
    for v in values:
        tail.next = Node(v)
        tail = tail.next
    return dummy.next

def add(a, b):
    dummy = Node(0)
    tail = dummy
    carry = 0
    while a or b or carry:
        s = carry + (a.data if a else 0) + (b.data if b else 0)
        carry, digit = divmod(s, 10)
        tail.next = Node(digit)
        tail = tail.next
        a = a.next if a else None
        b = b.next if b else None
    return dummy.next

r = add(build([2, 4, 3]), build([5, 6, 4]))     # 342 + 465 = 807
out = []
while r:
    out.append(r.data)
    r = r.next
print(out)
```

Output:

```text
[7, 0, 8]
```

## Problem 6: find the duplicate number with fast and slow (array as a linked list)
In a list of n + 1 numbers from 1..n, treat `i → a[i]` as a `next` pointer. The duplicate is where the cycle starts.

```python
a = [3, 1, 3, 4, 2]
slow = fast = a[0]
while True:
    slow = a[slow]
    fast = a[a[fast]]
    if slow == fast:
        break
slow = a[0]
while slow != fast:
    slow, fast = a[slow], a[fast]
print(slow)
```

Output:

```text
3
```

## Try yourself
1. Remove the n-th node from the end in one pass.
2. Reorder `1 2 3 4 5` into `1 5 2 4 3`.
3. Reverse the list in groups of k.

<!-- practice-link -->
**Next:** [Linked List and Fast/Slow Pointers: practice questions](08_linked_list_fast_slow_practice.md), 17 LeetCode problems by level (Infosys/Accenture, Zoho, Google/Amazon).
