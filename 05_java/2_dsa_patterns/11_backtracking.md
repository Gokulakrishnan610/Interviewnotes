# 11 – Backtracking

**Backtracking** is recursion that tries every choice: **choose → explore → undo**.

```java
void solve(/* state */) {
    if (/* finished */) { /* save the answer */ return; }
    for (/* each choice */) {
        // choose
        solve(/* next state */);
        // undo
    }
}
```

## Problem 1: all subsets
For each element there are two choices: take it or skip it. So there are 2ⁿ subsets.

```
                 []
          take 1 /  \ skip 1
             [1]      []
      take 2 / \     / \
       [1,2]  [1]  [2]  []
```

```java
import java.util.ArrayList;

public class Subsets {
    static void solve(int[] a, int i, ArrayList<Integer> cur) {
        if (i == a.length) {
            System.out.print(cur + " ");
            return;
        }
        cur.add(a[i]);                    // choose
        solve(a, i + 1, cur);             // explore
        cur.remove(cur.size() - 1);       // undo
        solve(a, i + 1, cur);             // explore without it
    }

    public static void main(String[] args) {
        solve(new int[]{1, 2, 3}, 0, new ArrayList<>());
        System.out.println();
    }
}
```

Output:

```text
[1, 2, 3] [1, 2] [1, 3] [1] [2, 3] [2] [3] []
```

## Problem 2: all permutations of a string
Swap each letter into position `i`, solve the rest, then swap back.

```java
public class Permutations {
    static void swap(char[] c, int i, int j) {
        char t = c[i];
        c[i] = c[j];
        c[j] = t;
    }

    static void solve(char[] c, int i) {
        if (i == c.length) {
            System.out.print(new String(c) + " ");
            return;
        }
        for (int j = i; j < c.length; j++) {
            swap(c, i, j);
            solve(c, i + 1);
            swap(c, i, j);       // undo
        }
    }

    public static void main(String[] args) {
        solve("abc".toCharArray(), 0);
        System.out.println();
    }
}
```

Output:

```text
abc acb bac bca cba cab
```

## Problem 3: combinations that add up to a target (reuse allowed)

```java
import java.util.ArrayList;

public class CombinationSum {
    static void solve(int[] a, int start, int left, ArrayList<Integer> cur) {
        if (left == 0) {
            System.out.println(cur);
            return;
        }
        for (int i = start; i < a.length; i++) {
            if (a[i] > left) continue;             // too big: skip
            cur.add(a[i]);
            solve(a, i, left - a[i], cur);         // i, not i + 1: the same number may be used again
            cur.remove(cur.size() - 1);
        }
    }

    public static void main(String[] args) {
        solve(new int[]{2, 3, 6, 7}, 0, 7, new ArrayList<>());
    }
}
```

Output:

```text
[2, 2, 3]
[7]
```

## Problem 4: N-Queens (n = 4)
Place one queen in each row so that no two share a column or diagonal.

```java
public class NQueens {
    static boolean safe(int[] col, int row, int c) {
        for (int r = 0; r < row; r++) {
            if (col[r] == c) return false;                       // same column
            if (Math.abs(col[r] - c) == row - r) return false;   // same diagonal
        }
        return true;
    }

    static boolean solve(int[] col, int row) {
        if (row == col.length) return true;
        for (int c = 0; c < col.length; c++) {
            if (safe(col, row, c)) {
                col[row] = c;                        // col[row] = column of this row's queen
                if (solve(col, row + 1)) return true;
                // no undo needed: col[row] is overwritten by the next try
            }
        }
        return false;
    }

    public static void main(String[] args) {
        int n = 4;
        int[] col = new int[n];
        if (solve(col, 0)) {
            for (int r = 0; r < n; r++) {
                for (int c = 0; c < n; c++) System.out.print(col[r] == c ? "Q " : ". ");
                System.out.println();
            }
        }
    }
}
```

Output:

```text
. Q . .
. . . Q
Q . . .
. . Q .
```

## Try yourself
1. Generate all valid bracket strings for n = 3. *(Add `(` if open < n, add `)` if close < open. There are 5)*
2. Letter combinations of a phone number `"23"`. *(9 answers)*
3. Find a path through a maze.
