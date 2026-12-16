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
