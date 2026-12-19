# 26 – Stack and Queue

```mermaid
flowchart LR
    subgraph S["Stack: last in, first out"]
        direction TB
        s3["30 ← top: push and pop here"] --- s2["20"] --- s1["10"]
    end
    subgraph Q["Queue: first in, first out"]
        direction LR
        q1["10 ← leaves first"] --- q2["20"] --- q3["30 ← joins at the back"]
    end
```

## Stack with a list
Use the **end** of a list: `append` = push, `pop` = pop, `a[-1]` = peek. All O(1).

```python
stack = []
stack.append(10)
stack.append(20)
stack.append(30)
print(stack, stack[-1])          # peek at the top
print(stack.pop(), stack.pop())  # 30 then 20
print(stack, len(stack), not stack)
```

Output:

```text
[10, 20, 30] 30
30 20
[10] 1 False
```

## Queue with deque
`list.pop(0)` is O(n) because every item shifts. `collections.deque` does both ends in O(1).

```python
from collections import deque

q = deque()
q.append("a")           # enqueue at the back
q.append("b")
q.append("c")
print(q.popleft())      # dequeue from the front
print(q, q[0], len(q))
```

Output:

```text
a
deque(['b', 'c']) b 2
```

Other queues: `queue.Queue` (thread-safe, for threads) and `heapq` (priority queue: smallest first).

## A Stack class (built on a linked list)

```python
class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next

class Stack:
    def __init__(self):
        self.top = None
        self.size = 0

    def push(self, x):
        self.top = Node(x, self.top)     # the new node points to the old top
        self.size += 1

    def pop(self):
        if self.top is None:
            raise IndexError("pop from empty stack")
        x = self.top.data
        self.top = self.top.next
        self.size -= 1
        return x

    def peek(self):
        return None if self.top is None else self.top.data

    def is_empty(self):
        return self.top is None

s = Stack()
for x in [1, 2, 3]:
    s.push(x)
print(s.pop(), s.peek(), s.size, s.is_empty())
```

Output:

```text
3 2 2 False
```

## A Queue class (linked list with head and tail)

```python
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Queue:
    def __init__(self):
        self.head = self.tail = None

    def enqueue(self, x):
        node = Node(x)
        if self.tail:
            self.tail.next = node
        else:
            self.head = node
        self.tail = node

    def dequeue(self):
        if self.head is None:
            raise IndexError("empty queue")
        x = self.head.data
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        return x

q = Queue()
for x in "xyz":
    q.enqueue(x)
print(q.dequeue(), q.dequeue(), q.head.data)
```

Output:

```text
x y z
```

## Classic stack problems

```python
# 1. Reverse a string with a stack
s = "zoho"
st = list(s)
print("".join(st.pop() for _ in range(len(st))))

# 2. Evaluate postfix: "2 3 4 * +" = 2 + 3 * 4
st = []
for tok in "2 3 4 * + 5 -".split():
    if tok.isdigit():
        st.append(int(tok))
    else:
        b, a = st.pop(), st.pop()         # the second operand comes off first
        st.append({"+": a + b, "-": a - b, "*": a * b, "/": a // b}[tok])
print(st[0])

# 3. Remove adjacent duplicates: "abbaca" → "ca"
st = []
for ch in "abbaca":
    if st and st[-1] == ch:
        st.pop()
    else:
        st.append(ch)
print("".join(st))
```

Output:

```text
ohoz
9
ca
```

## Infix to postfix (shunting yard)

```python
def to_postfix(expr):
    prec = {"+": 1, "-": 1, "*": 2, "/": 2, "^": 3}
    out, ops = [], []
    for ch in expr.replace(" ", ""):
        if ch.isalnum():
            out.append(ch)
        elif ch == "(":
            ops.append(ch)
        elif ch == ")":
            while ops[-1] != "(":
                out.append(ops.pop())
            ops.pop()                       # drop the "("
        else:
            while ops and ops[-1] != "(" and (prec[ops[-1]] > prec[ch] or (prec[ops[-1]] == prec[ch] and ch != "^")):
                out.append(ops.pop())
            ops.append(ch)
    while ops:
        out.append(ops.pop())
    return "".join(out)

print(to_postfix("a+b*(c^d-e)^(f+g*h)-i"))
print(to_postfix("(A+B)*C"))
```

Output:

```text
abcd^e-fgh*+^*+i-
AB+C*
```

## Queue with two stacks

```python
class MyQueue:
    def __init__(self):
        self.inbox, self.outbox = [], []

    def push(self, x):
        self.inbox.append(x)

    def pop(self):
        if not self.outbox:                 # refill only when empty: O(1) amortised
            while self.inbox:
                self.outbox.append(self.inbox.pop())
        return self.outbox.pop()

q = MyQueue()
for x in [1, 2, 3]:
    q.push(x)
print(q.pop(), q.pop())
q.push(4)
print(q.pop(), q.pop())
```

Output:

```text
1 2
3 4
```

More stack and queue problems, with pictures: [Stack and monotonic stack](../2_dsa_patterns/09_stack_and_monotonic_stack.md), [Graphs (BFS uses a queue)](../2_dsa_patterns/13_graphs.md).

## Try yourself
1. Implement a stack using one queue.
2. Check whether a string of brackets is balanced, and print the position of the first error.
3. Sliding window maximum with a deque.
