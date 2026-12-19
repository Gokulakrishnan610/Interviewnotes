# 12 – Trees

A **binary tree** has nodes with at most two children.

```
        1          ← root
       / \
      2   3        ← 2's children are 4 and 5
     / \
    4   5          ← leaves (no children)
```

**Binary search tree (BST):** everything on the left is smaller and everything on the right is bigger. Searching takes O(log n) if the tree is balanced, and O(n) if it is one long line.

## Traversals

| Name | Order | Tree above |
|---|---|---|
| Preorder | Root, Left, Right | 1 2 4 5 3 |
| Inorder | Left, Root, Right | 4 2 5 1 3 |
| Postorder | Left, Right, Root | 4 5 2 3 1 |
| Level order (BFS) | Level by level | 1 2 3 4 5 |

Inorder of a **BST** comes out sorted.

## Problem 1: traversals and height

<!-- how-it-works -->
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


```java
import java.util.ArrayDeque;

public class TreeBasics {
    static class Node {
        int val;
        Node left, right;
        Node(int val) { this.val = val; }
    }

    static void inorder(Node n) {
        if (n == null) return;
        inorder(n.left);
        System.out.print(n.val + " ");      // move this line for preorder or postorder
        inorder(n.right);
    }

    static void levelOrder(Node root) {
        ArrayDeque<Node> queue = new ArrayDeque<>();
        queue.offer(root);
        while (!queue.isEmpty()) {
            int size = queue.size();        // how many nodes are in this level
            for (int i = 0; i < size; i++) {
                Node n = queue.poll();
                System.out.print(n.val + " ");
                if (n.left != null) queue.offer(n.left);
                if (n.right != null) queue.offer(n.right);
            }
            System.out.print("| ");
        }
        System.out.println();
    }

    static int height(Node n) {
        if (n == null) return 0;
        return 1 + Math.max(height(n.left), height(n.right));
    }

    public static void main(String[] args) {
        Node root = new Node(1);
        root.left = new Node(2);
        root.right = new Node(3);
        root.left.left = new Node(4);
        root.left.right = new Node(5);
        inorder(root);
        System.out.println();
        levelOrder(root);
        System.out.println("height " + height(root));
    }
}
```

Output:

```text
4 2 5 1 3
1 | 2 3 | 4 5 |
height 3
```

**The tree recipe:** solve the left side, solve the right side, combine. `height` is the simplest example.

## Problem 2: BST insert, search and validate
To validate, every node must lie inside a range. Comparing only with its children is **not** enough.

<!-- how-it-works -->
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
| 60 | 50 → 70 → (null) | not found |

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


```java
public class BstDemo {
    static class Node {
        int val;
        Node left, right;
        Node(int val) { this.val = val; }
    }

    static Node insert(Node n, int v) {
        if (n == null) return new Node(v);
        if (v < n.val) n.left = insert(n.left, v);
        else if (v > n.val) n.right = insert(n.right, v);
        return n;
    }

    static boolean search(Node n, int v) {
        while (n != null) {
            if (v == n.val) return true;
            n = v < n.val ? n.left : n.right;
        }
        return false;
    }

    static boolean valid(Node n, long min, long max) {
        if (n == null) return true;
        if (n.val <= min || n.val >= max) return false;
        return valid(n.left, min, n.val) && valid(n.right, n.val, max);
    }

    public static void main(String[] args) {
        Node root = null;
        for (int v : new int[]{50, 30, 70, 20, 40}) root = insert(root, v);
        System.out.println(search(root, 40) + " " + search(root, 60));
        System.out.println(valid(root, Long.MIN_VALUE, Long.MAX_VALUE));
        root.left.right.val = 55;          // 55 is on the left side of 50: wrong
        System.out.println(valid(root, Long.MIN_VALUE, Long.MAX_VALUE));
    }
}
```

Output:

```text
true false
true
false
```

## Problem 3: lowest common ancestor
Find the deepest node that has both p and q under it. If p is found on one side and q on the other, this node is the answer.

<!-- how-it-works -->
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
| lca(3) | null | null | null |
| lca(1) | 2 | null | 2 → answer 2 |

For p = 4, q = 3: `lca(2)` returns 4 (only its left side found something), `lca(3)` returns 3, so `lca(1)` gets something from both sides and the answer is **1**.


```java
public class LcaDemo {
    static class Node {
        int val;
        Node left, right;
        Node(int val, Node left, Node right) { this.val = val; this.left = left; this.right = right; }
    }

    static Node lca(Node n, int p, int q) {
        if (n == null || n.val == p || n.val == q) return n;
        Node l = lca(n.left, p, q), r = lca(n.right, p, q);
        if (l != null && r != null) return n;
        return l != null ? l : r;
    }

    public static void main(String[] args) {
        Node left = new Node(2, new Node(4, null, null), new Node(5, null, null));
        Node root = new Node(1, left, new Node(3, null, null));
        System.out.println(lca(root, 4, 5).val + " " + lca(root, 4, 3).val);
    }
}
```

Output:

```text
2 1
```

## Try yourself
1. Count the leaf nodes.
2. Mirror a tree. *(Swap left and right at every node.)*
3. Left view of a tree. *(The first node of each level.)*
4. Find the diameter. *(At each node: left height + right height.)*

<!-- practice-link -->
**Next:** [Trees: practice questions](12_trees_practice.md), 21 LeetCode problems by level (Infosys/Accenture, Zoho, Google/Amazon).
