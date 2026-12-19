# 08 – Linked List and Fast/Slow Pointers

A **linked list** is a chain of nodes. Each node holds a value and the address of the next node.

```
head → [1 | •] → [2 | •] → [3 | •] → null
```

```java
class Node {          // a small class: your own data type holding two things
    int val;
    Node next;
    Node(int val) { this.val = val; }    // constructor: runs when you write new Node(5)
}
```

Classes and constructors are fully explained in part 3. This much is enough for now.

| | Array | Linked list |
|---|---|---|
| Get the i-th element | O(1) | O(n) |
| Insert at the front | O(n) | O(1) |
| Memory | Side by side | Anywhere, plus space for the links |

## Problem 1: build, print and reverse a list
For each node, save the next one, turn the arrow backwards, then move ahead.

```
null ← 1    2 → 3 → null        prev = 1, cur = 2
null ← 1 ← 2    3 → null        prev = 2, cur = 3
null ← 1 ← 2 ← 3                prev = 3, cur = null → the new head is prev
```

<!-- how-it-works -->
**How it works, step by step**

Before:

```mermaid
flowchart LR
    h([head]) --> a1((1)) --> a2((2)) --> a3((3)) --> a4((4)) --> n([null])
```

After `reverse`:

```mermaid
flowchart LR
    h([new head]) --> b4((4)) --> b3((3)) --> b2((2)) --> b1((1)) --> n([null])
```

Each step turns one arrow around:

| cur | save next | turn the arrow | prev becomes | cur becomes |
|---|---|---|---|---|
| 1 | 2 | 1.next = null | 1 | 2 |
| 2 | 3 | 2.next = 1 | 2 | 3 |
| 3 | 4 | 3.next = 2 | 3 | 4 |
| 4 | null | 4.next = 3 | 4 | null |


```java
public class ReverseList {
    static class Node {
        int val;
        Node next;
        Node(int val) { this.val = val; }
    }

    static Node build(int... values) {
        Node dummy = new Node(0), tail = dummy;     // a dummy head avoids special cases
        for (int v : values) {
            tail.next = new Node(v);
            tail = tail.next;
        }
        return dummy.next;
    }

    static Node reverse(Node head) {
        Node prev = null, cur = head;
        while (cur != null) {
            Node next = cur.next;     // save
            cur.next = prev;          // turn the arrow
            prev = cur;               // move both
            cur = next;
        }
        return prev;
    }

    static void print(Node n) {
        while (n != null) {
            System.out.print(n.val + " -> ");
            n = n.next;
        }
        System.out.println("null");
    }

    public static void main(String[] args) {
        Node head = build(1, 2, 3, 4);
        print(head);
        print(reverse(head));
    }
}
```

Output:

```text
1 -> 2 -> 3 -> 4 -> null
4 -> 3 -> 2 -> 1 -> null
```

## Problem 2: middle node and cycle (fast and slow)
`slow` moves 1 step and `fast` moves 2.
- **Middle:** when `fast` reaches the end, `slow` is at the middle.
- **Cycle:** on a circular track, the faster runner always meets the slower one. If they meet, there is a cycle.

<!-- how-it-works -->
**How it works, step by step**

**Middle.** When `fast` can't move two more steps, `slow` is in the middle:

```mermaid
flowchart LR
    c1((1)) --> c2((2)) --> c3((3)):::ok --> c4((4)) --> c5((5)) --> cn([null])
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


```java
public class FastSlow {
    static class Node {
        int val;
        Node next;
        Node(int val) { this.val = val; }
    }

    static Node middle(Node head) {
        Node slow = head, fast = head;
        while (fast != null && fast.next != null) {
            slow = slow.next;
            fast = fast.next.next;
        }
        return slow;
    }

    static boolean hasCycle(Node head) {
        Node slow = head, fast = head;
        while (fast != null && fast.next != null) {
            slow = slow.next;
            fast = fast.next.next;
            if (slow == fast) return true;
        }
        return false;
    }

    public static void main(String[] args) {
        Node a = new Node(1), b = new Node(2), c = new Node(3), d = new Node(4), e = new Node(5);
        a.next = b; b.next = c; c.next = d; d.next = e;
        System.out.println(middle(a).val + " " + hasCycle(a));
        e.next = b;                      // join the end back to node 2
        System.out.println(hasCycle(a));
    }
}
```

Output:

```text
3 false
true
```

## Problem 3: merge two sorted lists

<!-- how-it-works -->
**How it works, step by step**

A = 1 → 3 → 5, B = 2 → 4. Blue nodes come from A, orange from B:

```mermaid
flowchart LR
    m1((1)):::a --> m2((2)):::b --> m3((3)):::a --> m4((4)):::b --> m5((5)):::a --> mn([null])
classDef a fill:#1565c0,color:#fff,stroke:#0d47a1
classDef b fill:#ef6c00,color:#fff,stroke:#e65100
```

| A head | B head | Decision | Merged so far |
|---|---|---|---|
| 1 | 2 | 1 ≤ 2: take 1 from A | `[1]` |
| 3 | 2 | 2 < 3: take 2 from B | `[1, 2]` |
| 3 | 4 | 3 ≤ 4: take 3 from A | `[1, 2, 3]` |
| 5 | 4 | 4 < 5: take 4 from B | `[1, 2, 3, 4]` |
| 5 | null | one list empty: attach the rest | `[1, 2, 3, 4, 5]` |


```java
public class MergeLists {
    static class Node {
        int val;
        Node next;
        Node(int val, Node next) { this.val = val; this.next = next; }
    }

    static Node merge(Node a, Node b) {
        Node dummy = new Node(0, null), tail = dummy;
        while (a != null && b != null) {
            if (a.val <= b.val) { tail.next = a; a = a.next; }
            else { tail.next = b; b = b.next; }
            tail = tail.next;
        }
        tail.next = (a != null) ? a : b;      // attach whatever is left
        return dummy.next;
    }

    public static void main(String[] args) {
        Node a = new Node(1, new Node(3, new Node(5, null)));
        Node b = new Node(2, new Node(4, null));
        for (Node n = merge(a, b); n != null; n = n.next) System.out.print(n.val + " ");
        System.out.println();
    }
}
```

Output:

```text
1 2 3 4 5
```

## Try yourself
1. Remove the n-th node from the end. *(Move `fast` n steps first, then move both together.)*
2. Check whether a linked list is a palindrome. *(Find the middle, reverse the second half, compare.)*
3. Find where a cycle starts. *(After they meet, move one pointer to the head and move both 1 step at a time.)*

<!-- practice-link -->
**Next:** [Linked List and Fast/Slow Pointers: practice questions](08_linked_list_fast_slow_practice.md), 17 LeetCode problems by level (Infosys/Accenture, Zoho, Google/Amazon).
