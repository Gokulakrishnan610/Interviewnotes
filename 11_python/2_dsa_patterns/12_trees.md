# 12 – Trees

A **binary tree** is made of nodes; each node has a value and up to two children, `left` and `right`. The top node is the **root**; nodes with no children are **leaves**.

```python
class Node:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
```

| Term | Meaning |
|---|---|
| Height | Number of nodes on the longest root-to-leaf path |
| Depth of a node | How far it is from the root |
| BST | Left subtree < node < right subtree, for every node |
| Balanced | Left and right heights differ by at most 1 everywhere |

## Traversals

| Order | Visit | Use |
|---|---|---|
| Preorder | node, left, right | Copy a tree, print structure |
| Inorder | left, node, right | **Sorted order of a BST** |
| Postorder | left, right, node | Delete a tree, compute sizes and heights |
| Level order | level by level (a queue) | Shortest depth, printing levels |

## Problem 1: traversals and height

**How it works, step by step**

```mermaid
flowchart TD
    n1((1)) --> n2((2))
    n1 --> n3((3))
    n2 --> n4((4))
    n2 --> n5((5))
```

**When each node is printed** in every traversal:

| Node | Preorder | Inorder | Postorder | Level order |
|---|---|---|---|---|
| 1 | 1st | 4th | 5th | 1st |
| 2 | 2nd | 2nd | 3rd | 2nd |
| 4 | 3rd | 1st | 1st | 4th |
| 5 | 4th | 3rd | 2nd | 5th |
| 3 | 5th | 5th | 4th | 3rd |

**Level order with a queue.** `size` = how many nodes are in this level:

| Level | Queue size at start | Printed | Queue after (children added) |
|---|---|---|---|
| 0 | 1 | 1 | `[2, 3]` |
| 1 | 2 | 2 3 | `[4, 5]` |
| 2 | 2 | 4 5 | (empty) |

**Height**, computed from the bottom up (empty child = 0):

```mermaid
flowchart TD
    h1["1 : 1 + max(2, 1) = 3"] --> h2["2 : 1 + max(1, 1) = 2"]
    h1 --> h3["3 : 1 + max(0, 0) = 1"]
    h2 --> h4["4 : 1"]
    h2 --> h5["5 : 1"]
```

```python
from collections import deque

class Node:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def preorder(n):
    return [n.val] + preorder(n.left) + preorder(n.right) if n else []

def inorder(n):
    return inorder(n.left) + [n.val] + inorder(n.right) if n else []

def postorder(n):
    return postorder(n.left) + postorder(n.right) + [n.val] if n else []

def levels(root):
    out, q = [], deque([root])
    while q:
        level = []
        for _ in range(len(q)):          # exactly the nodes of this level
            n = q.popleft()
            level.append(n.val)
            if n.left:
                q.append(n.left)
            if n.right:
                q.append(n.right)
        out.append(level)
    return out

def height(n):
    return 0 if n is None else 1 + max(height(n.left), height(n.right))

root = Node(1, Node(2, Node(4), Node(5)), Node(3))
print(preorder(root), inorder(root), postorder(root))
print(levels(root), height(root))
```

Output:

```text
[1, 2, 4, 5, 3] [4, 2, 5, 1, 3] [4, 5, 2, 3, 1]
[[1], [2, 3], [4, 5]] 3
```

## Problem 2: BST insert, search and validate

**How it works, step by step**

Inserting 50, 30, 70, 20, 40 (smaller goes left, bigger goes right):

```mermaid
flowchart TD
    b50((50)) --> b30((30))
    b50 --> b70((70))
    b30 --> b20((20))
    b30 --> b40((40))
```

| Search | Path (smaller → left, bigger → right) | Result |
|---|---|---|
| 40 | 50 → 30 → 40 | found |
| 60 | 50 → 70 → (None) | not found |

**Validate.** After changing 40 to 55, 55 is bigger than its parent 30 (so the parent check passes) but it sits on the **left** of 50:

```mermaid
flowchart TD
    v50((50)) --> v30((30))
    v50 --> v70((70))
    v30 --> v20((20))
    v30 --> v55((55)):::bad
classDef bad fill:#b71c1c,color:#fff,stroke:#7f0000
```

| Node | Allowed range (min, max) | OK? |
|---|---|---|
| 50 | (−∞, +∞) | yes |
| 30 | (−∞, 50) | yes |
| 20 | (−∞, 30) | yes |
| 55 | (30, 50) | **no: 55 ≥ 50 → invalid** |

```python
class Node:
    def __init__(self, val):
        self.val, self.left, self.right = val, None, None

def insert(root, val):
    if root is None:
        return Node(val)
    if val < root.val:
        root.left = insert(root.left, val)
    else:
        root.right = insert(root.right, val)
    return root

def search(root, val):
    while root and root.val != val:
        root = root.left if val < root.val else root.right
    return root is not None

def is_bst(n, lo=float("-inf"), hi=float("inf")):
    if n is None:
        return True
    if not (lo < n.val < hi):          # must fit the range set by ALL ancestors
        return False
    return is_bst(n.left, lo, n.val) and is_bst(n.right, n.val, hi)

root = None
for v in map(int, input().split()):
    root = insert(root, v)
print(search(root, 40), search(root, 60), is_bst(root))
root.left.right.val = 55              # 40 becomes 55: bigger than 50, but on the left of 50
print(is_bst(root))
```

Input:

```input
50 30 70 20 40
```

Output:

```text
True False True
False
```

**Common mistake:** checking only `left.val < node.val < right.val`. That passes the broken tree above, because 55 > 30 is fine for its parent. Each node must fit the range from **all** its ancestors.

## Problem 3: lowest common ancestor

**How it works, step by step**

```mermaid
flowchart TD
    n1((1)) --> n2((2)):::a
    n1 --> n3((3))
    n2 --> n4((4)):::ok
    n2 --> n5((5)):::ok
classDef ok fill:#2e7d32,color:#fff,stroke:#1b5e20
classDef a fill:#1565c0,color:#fff,stroke:#0d47a1
```

For p = 4, q = 5, each call returns what it found below it:

| Call | Left returns | Right returns | This call returns |
|---|---|---|---|
| lca(4) | – | – | 4 (it is p) |
| lca(5) | – | – | 5 (it is q) |
| lca(2) | 4 | 5 | **2** (found on both sides) |
| lca(3) | None | None | None |
| lca(1) | 2 | None | 2 → answer 2 |

For p = 4, q = 3: `lca(2)` returns 4 (only its left side found something), `lca(3)` returns 3, so `lca(1)` gets something from both sides and the answer is **1**.

```python
class Node:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def lca(n, p, q):
    if n is None or n.val in (p, q):
        return n
    left = lca(n.left, p, q)
    right = lca(n.right, p, q)
    if left and right:                # p on one side, q on the other
        return n
    return left or right

root = Node(1, Node(2, Node(4), Node(5)), Node(3))
print(lca(root, 4, 5).val, lca(root, 4, 3).val)
```

Output:

```text
2 1
```

## Problem 4: views, diameter and mirror

```python
from collections import deque

class Node:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right

root = Node(1, Node(2, Node(4), Node(5, Node(7))), Node(3, None, Node(6)))

def left_view(root):
    out, q = [], deque([root])
    while q:
        out.append(q[0].val)                  # first node of each level
        for _ in range(len(q)):
            n = q.popleft()
            q.extend(c for c in (n.left, n.right) if c)
    return out

best = 0
def depth(n):                                 # diameter = longest path between two nodes
    global best
    if n is None:
        return 0
    l, r = depth(n.left), depth(n.right)
    best = max(best, l + r)
    return 1 + max(l, r)

def mirror(n):
    if n:
        n.left, n.right = mirror(n.right), mirror(n.left)
    return n

def inorder(n):
    return inorder(n.left) + [n.val] + inorder(n.right) if n else []

print(left_view(root))
depth(root)
print(best)
print(inorder(mirror(root)))
```

Output:

```text
[1, 2, 4, 7]
5
[6, 3, 1, 5, 7, 2, 4]
```

## Problem 5: build a tree from a level-order list (how judges give trees)

```python
from collections import deque

class Node:
    def __init__(self, val):
        self.val, self.left, self.right = val, None, None

def build(tokens):                            # "N" means no node
    if not tokens or tokens[0] == "N":
        return None
    root = Node(int(tokens[0]))
    q = deque([root])
    i = 1
    while q and i < len(tokens):
        n = q.popleft()
        if tokens[i] != "N":
            n.left = Node(int(tokens[i]))
            q.append(n.left)
        i += 1
        if i < len(tokens) and tokens[i] != "N":
            n.right = Node(int(tokens[i]))
            q.append(n.right)
        i += 1
    return root

def path_sums(n, cur=0):                      # sum along every root-to-leaf path
    if n is None:
        return []
    cur += n.val
    if not n.left and not n.right:
        return [cur]
    return path_sums(n.left, cur) + path_sums(n.right, cur)

root = build(input().split())
print(path_sums(root))
```

Input:

```input
10 5 -3 3 2 N 11
```

Output:

```text
[18, 17, 18]
```

## Try yourself
1. Check whether two trees are identical, and whether one is a mirror of the other.
2. k-th smallest element in a BST (inorder, stop at k).
3. Zig-zag level order.
4. Convert a sorted list into a balanced BST.

<!-- practice-link -->
**Next:** [Trees: practice questions](12_trees_practice.md), 21 LeetCode problems by level (Infosys/Accenture, Zoho, Google/Amazon).
