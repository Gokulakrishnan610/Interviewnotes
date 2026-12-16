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
