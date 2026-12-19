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

<!-- how-it-works -->
**How it works, step by step**

```mermaid
flowchart TD
    r["[ ]"] -- "take 1" --> a["[1]"]
    r -- "skip 1" --> b["[ ]"]
    a -- "take 2" --> a1["[1,2]"]
    a -- "skip 2" --> a2["[1]"]
    b -- "take 2" --> b1["[2]"]
    b -- "skip 2" --> b2["[ ]"]
    a1 -- "take 3" --> L1["[1,2,3]"]:::ok
    a1 -- "skip 3" --> L2["[1,2]"]:::ok
    a2 -- "take 3" --> L3["[1,3]"]:::ok
    a2 -- "skip 3" --> L4["[1]"]:::ok
    b1 -- "take 3" --> L5["[2,3]"]:::ok
    b1 -- "skip 3" --> L6["[2]"]:::ok
    b2 -- "take 3" --> L7["[3]"]:::ok
    b2 -- "skip 3" --> L8["[ ]"]:::ok
classDef ok fill:#2e7d32,color:#fff,stroke:#1b5e20
```

Every path from the top to a green leaf is one subset. The program walks the tree left to right, so it prints the leaves in this order. Going back up a level is the **undo** (`cur.remove`).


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

<!-- how-it-works -->
**How it works, step by step**

```mermaid
flowchart TD
    p["abc : fix position 0"] -- "swap 0,0" --> p1["abc : fix position 1"]
    p -- "swap 0,1" --> p2["bac : fix position 1"]
    p -- "swap 0,2" --> p3["cba : fix position 1"]
    p1 -- "swap 1,1" --> q1["abc"]:::ok
    p1 -- "swap 1,2" --> q2["acb"]:::ok
    p2 -- "swap 1,1" --> q3["bac"]:::ok
    p2 -- "swap 1,2" --> q4["bca"]:::ok
    p3 -- "swap 1,1" --> q5["cba"]:::ok
    p3 -- "swap 1,2" --> q6["cab"]:::ok
classDef ok fill:#2e7d32,color:#fff,stroke:#1b5e20
```

Level 1 chooses the first letter, level 2 the second; the last letter is then fixed. After each child the swap is undone, so the next branch starts from the same string.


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

<!-- how-it-works -->
**How it works, step by step**

```mermaid
flowchart TD
    r["need 7"] -- "+2" --> a["[2] need 5"]
    r -- "+3" --> b["[3] need 4"]
    r -- "+6" --> c["[6] need 1"]:::bad
    r -- "+7" --> d["[7] need 0"]:::ok
    a -- "+2" --> a1["[2,2] need 3"]
    a -- "+3" --> a2["[2,3] need 2"]:::bad
    a1 -- "+2" --> a11["[2,2,2] need 1"]:::bad
    a1 -- "+3" --> a12["[2,2,3] need 0"]:::ok
    b -- "+3" --> b1["[3,3] need 1"]:::bad
classDef ok fill:#2e7d32,color:#fff,stroke:#1b5e20
classDef bad fill:#b71c1c,color:#fff,stroke:#7f0000
```

Green = sum reached 7 (printed). Red = no allowed number is small enough, so that branch stops. Numbers bigger than what is still needed are never tried (`continue`), and a branch only uses numbers from its own position onward, so `[3, 2, 2]` is never made again.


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

<!-- how-it-works -->
**How it works, step by step**

The search, row by row (columns are numbered 0 to 3):

| Row | Column | What happens | Queens so far (column of each row) |
|---|---|---|---|
| 0 | 0 | safe: place queen | 0 |
| 1 | 2 | safe: place queen | 0 2 |
| 2 | – | no safe column: go back up | 0 2 |
| 1 | 2 | dead end below: remove queen, try next column | 0 |
| 1 | 3 | safe: place queen | 0 3 |
| 2 | 1 | safe: place queen | 0 3 1 |
| 3 | – | no safe column: go back up | 0 3 1 |
| 2 | 1 | dead end below: remove queen, try next column | 0 3 |
| 1 | 3 | dead end below: remove queen, try next column | 0 |
| 0 | 0 | dead end below: remove queen, try next column |  |
| 0 | 1 | safe: place queen | 1 |
| 1 | 3 | safe: place queen | 1 3 |
| 2 | 0 | safe: place queen | 1 3 0 |
| 3 | 2 | safe: place queen | 1 3 0 2 |

Final board, queens at columns 1, 3, 0, 2:

|  | col 0 | col 1 | col 2 | col 3 |
|---|---|---|---|---|
| row 0 | · | **Q** | · | · |
| row 1 | · | · | · | **Q** |
| row 2 | **Q** | · | · | · |
| row 3 | · | · | **Q** | · |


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

<!-- practice-link -->
**Next:** [Backtracking: practice questions](11_backtracking_practice.md), 14 LeetCode problems by level (Infosys/Accenture, Zoho, Google/Amazon).
