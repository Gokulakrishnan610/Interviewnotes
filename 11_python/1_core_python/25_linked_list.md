# 25 – Linked List (complete)

A **linked list** is a chain of **nodes**. Each node holds a value and a **reference to the next node**. The list only remembers the first node, the **head**. The last node points to `None`.

```mermaid
flowchart LR
    H([head]) --> A["10 | next"] --> B["20 | next"] --> C["30 | next"] --> N([None])
```

## List vs linked list

| | Python list (array) | Linked list |
|---|---|---|
| Get the i-th item | O(1) | O(n): walk from the head |
| Insert / delete at the front | O(n): everything shifts | **O(1)** |
| Insert / delete in the middle, once you are at the node | O(n) | **O(1)** |
| Memory | One block | Scattered nodes plus a pointer each |

Python has no built-in linked list class (`collections.deque` is implemented as a linked list of blocks). In interviews you **build it yourself** with a `Node` class.

## The Node class and building a list

```python
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None          # no next node yet

def build(values):                # Python list → linked list, returns the head
    head = tail = None
    for v in values:
        node = Node(v)
        if head is None:
            head = tail = node
        else:
            tail.next = node      # link the old tail to the new node
            tail = node
    return head

def show(head):
    parts = []
    cur = head
    while cur:                    # walk until we fall off the end
        parts.append(str(cur.data))
        cur = cur.next
    print(" -> ".join(parts + ["None"]))

head = build([10, 20, 30])
show(head)
print(head.data, head.next.data, head.next.next.data, head.next.next.next)
```

Output:

```text
10 -> 20 -> 30 -> None
10 20 30 None
```

## A complete LinkedList class

```python
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def __len__(self):
        return self.size

    def __str__(self):
        parts, cur = [], self.head
        while cur:
            parts.append(str(cur.data))
            cur = cur.next
        return " -> ".join(parts) if parts else "empty"

    def insert_front(self, data):           # O(1)
        node = Node(data)
        node.next = self.head
        self.head = node
        self.size += 1

    def insert_end(self, data):             # O(n): walk to the last node
        node = Node(data)
        if self.head is None:
            self.head = node
        else:
            cur = self.head
            while cur.next:
                cur = cur.next
            cur.next = node
        self.size += 1

    def insert_at(self, index, data):       # 0 = front
        if index <= 0 or self.head is None:
            return self.insert_front(data)
        cur = self.head
        for _ in range(index - 1):          # stop at the node BEFORE the position
            if cur.next is None:
                break
            cur = cur.next
        node = Node(data)
        node.next = cur.next
        cur.next = node
        self.size += 1

    def delete_value(self, value):          # remove the first node with this value
        if self.head is None:
            return False
        if self.head.data == value:
            self.head = self.head.next
            self.size -= 1
            return True
        cur = self.head
        while cur.next and cur.next.data != value:
            cur = cur.next
        if cur.next is None:
            return False
        cur.next = cur.next.next            # skip over the node
        self.size -= 1
        return True

    def delete_at(self, index):
        if index == 0:
            removed = self.head.data
            self.head = self.head.next
        else:
            cur = self.head
            for _ in range(index - 1):
                cur = cur.next
            removed = cur.next.data
            cur.next = cur.next.next
        self.size -= 1
        return removed

    def search(self, value):                # index or -1
        cur, i = self.head, 0
        while cur:
            if cur.data == value:
                return i
            cur, i = cur.next, i + 1
        return -1

    def reverse(self):
        prev, cur = None, self.head
        while cur:
            nxt = cur.next                  # remember the rest
            cur.next = prev                 # turn the arrow around
            prev, cur = cur, nxt
        self.head = prev

ll = LinkedList()
for x in [30, 40]:
    ll.insert_end(x)
ll.insert_front(10)
ll.insert_at(1, 20)
print(ll, "| size", len(ll))
ll.insert_at(99, 50)
print(ll)
print(ll.delete_value(30), ll.delete_value(7), ll)
print(ll.delete_at(0), ll)
print(ll.search(40), ll.search(7))
ll.reverse()
print(ll)
```

Output:

```text
10 -> 20 -> 30 -> 40 | size 4
10 -> 20 -> 30 -> 40 -> 50
True False 10 -> 20 -> 40 -> 50
10 20 -> 40 -> 50
1 -1
50 -> 40 -> 20
```

## How each operation moves the arrows

**Insert at the front:** the new node points to the old head, then becomes the head.

```mermaid
flowchart LR
    N["new 5"]:::ok -- "1. node.next = head" --> A((10)) --> B((20)) --> X([None])
    H([head]) -. "2. head = node" .-> N
    classDef ok fill:#2e7d32,color:#fff
```

**Insert after node 20:** first link the new node to what comes after, **then** link 20 to the new node. Doing it the other way round loses the rest of the list.

```mermaid
flowchart LR
    A((10)) --> B((20))
    B -- "2. cur.next = node" --> N((25)):::ok
    N -- "1. node.next = cur.next" --> C((30)) --> X([None])
    classDef ok fill:#2e7d32,color:#fff
```

**Delete 30:** make the node before it point past it. Nothing points to 30 any more, so Python's garbage collector frees it.

```mermaid
flowchart LR
    A((10)) --> B((20))
    B -- "cur.next = cur.next.next" --> D((40))
    C((30)):::bad --> D
    D --> X([None])
    classDef bad fill:#b71c1c,color:#fff
```

## Reverse, step by step

```steps
1 2 3 4 :: cur=0 :: Start: prev = None (nothing reversed yet), cur = node 1. :: noindex
1 2 3 4 :: prev=0 cur=1 :: Save nxt = 2. Point 1 back to None. Move: prev = 1, cur = 2. :: g=0 noindex
1 2 3 4 :: prev=1 cur=2 :: Point 2 back to 1. Now 2 → 1 → None. :: g=0..1 noindex
1 2 3 4 :: prev=2 cur=3 :: Point 3 back to 2. :: g=0..2 noindex
1 2 3 4 :: prev=3 :: Point 4 back to 3; cur becomes None. **prev (4) is the new head**: 4 → 3 → 2 → 1 → None :: g=0..3 noindex
```

Green = nodes whose arrow has already been turned around. The recursive version:

```python
class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next

def reverse_rec(head):
    if head is None or head.next is None:
        return head
    new_head = reverse_rec(head.next)   # reverse the rest
    head.next.next = head               # the next node points back to me
    head.next = None
    return new_head

head = Node(1, Node(2, Node(3, Node(4))))
head = reverse_rec(head)
cur = head
while cur:
    print(cur.data, end=" ")
    cur = cur.next
print()
```

Output:

```text
4 3 2 1
```

## Doubly linked list
Each node also points to the **previous** node, so you can walk both ways and delete a node in O(1) when you have it.

```mermaid
flowchart LR
    N1([None]) -- prev --- A((1))
    A <--> B((2))
    B <--> C((3))
    C -- next --> N2([None])
```

```python
class DNode:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

class DoublyLinkedList:
    def __init__(self):
        self.head = self.tail = None

    def append(self, data):
        node = DNode(data)
        if self.tail is None:
            self.head = self.tail = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node

    def remove(self, node):                 # O(1): no searching needed
        if node.prev:
            node.prev.next = node.next
        else:
            self.head = node.next
        if node.next:
            node.next.prev = node.prev
        else:
            self.tail = node.prev

    def forward(self):
        out, cur = [], self.head
        while cur:
            out.append(cur.data)
            cur = cur.next
        return out

    def backward(self):
        out, cur = [], self.tail
        while cur:
            out.append(cur.data)
            cur = cur.prev
        return out

d = DoublyLinkedList()
for x in [1, 2, 3, 4]:
    d.append(x)
d.remove(d.head.next)                       # remove 2
print(d.forward(), d.backward())
```

Output:

```text
[1, 3, 4] [4, 3, 1]
```

An LRU cache is a dict plus a doubly linked list: the dict finds the node in O(1), the list moves it to the front in O(1).

## Circular linked list
The last node points back to the head instead of `None`. Used for round-robin turns, and the Josephus problem.

```python
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def josephus(n, k):            # n people in a circle, every k-th is removed
    head = Node(1)
    cur = head
    for i in range(2, n + 1):
        cur.next = Node(i)
        cur = cur.next
    cur.next = head            # close the circle; cur is the node before head
    order = []
    while cur.next is not cur:
        for _ in range(k - 1):
            cur = cur.next
        order.append(cur.next.data)
        cur.next = cur.next.next          # remove the k-th person
    return order, cur.data

print(josephus(7, 3))
```

Output:

```text
([3, 6, 2, 7, 5, 1], 4)
```

## Common interview problems on linked lists

| Problem | Idea | Where |
|---|---|---|
| Middle node | slow moves 1, fast moves 2 | [Fast and slow pointers](../2_dsa_patterns/08_linked_list_fast_slow.md) |
| Detect a cycle | slow and fast meet | same page |
| Reverse | three pointers prev, cur, nxt | above and same page |
| Merge two sorted lists | dummy head, pick the smaller | same page |
| Remove the n-th node from the end | fast goes n ahead first | below |
| Palindrome list | reverse the second half and compare | below |
| Intersection of two lists | walk both, switch heads at the end | below |

```python
class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next

def build(values):
    dummy = Node(0)
    cur = dummy
    for v in values:
        cur.next = Node(v)
        cur = cur.next
    return dummy.next

def to_list(head):
    out = []
    while head:
        out.append(head.data)
        head = head.next
    return out

def remove_nth_from_end(head, n):
    dummy = Node(0, head)
    fast = slow = dummy
    for _ in range(n + 1):       # fast goes n + 1 steps ahead
        fast = fast.next
    while fast:
        fast, slow = fast.next, slow.next
    slow.next = slow.next.next   # slow is just before the node to remove
    return dummy.next

def is_palindrome(head):
    values = to_list(head)       # simple O(n)-space way
    return values == values[::-1]

def intersection(a, b):
    p, q = a, b
    while p is not q:            # each walks a + b nodes in total, so they meet
        p = p.next if p else b
        q = q.next if q else a
    return p

print(to_list(remove_nth_from_end(build([1, 2, 3, 4, 5]), 2)))
print(is_palindrome(build([1, 2, 2, 1])), is_palindrome(build([1, 2, 3])))
common = build([8, 9])
a = Node(1, Node(2, common))
b = Node(5, common)
print(intersection(a, b).data)
```

Output:

```text
[1, 2, 3, 5]
True False
8
```

## Try yourself
1. Remove duplicates from a sorted linked list.
2. Add two numbers stored as linked lists of digits (in reverse order).
3. Rotate a linked list right by k places.
4. Split a list into odd-position and even-position nodes.
