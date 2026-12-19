# 14 – Dynamic Programming (DP)

**DP = recursion + remembering answers.** Use it when the same small problem is solved again and again.

```
fib(5)
├─ fib(4)
│   ├─ fib(3) ...
│   └─ fib(2) ...
└─ fib(3)  ← calculated again!
```

## The 4 steps
1. **State:** what does `dp[i]` mean? Say it in one sentence.
2. **Formula:** how do I get `dp[i]` from smaller answers?
3. **Base case:** the answers you already know.
4. **Order:** fill from small to big.

| Way | How | Also called |
|---|---|---|
| Recursion + saved answers | Start from the big problem | Top-down, memoization |
| Loop + table | Start from the base case | Bottom-up, tabulation |

## Problem 1: Fibonacci in three ways

<!-- how-it-works -->
**How it works, step by step**

The plain recursion for `fib(5)`. Red calls repeat work that was already done somewhere else:

```mermaid
flowchart TD
    f5["fib 5"] --> f4["fib 4"]
    f5 --> f3a["fib 3"]:::bad
    f4 --> f3b["fib 3"]
    f4 --> f2a["fib 2"]:::bad
    f3b --> f2b["fib 2"]
    f3b --> f1a["fib 1"]
    f2b --> f1b["fib 1"]
    f2b --> f0a["fib 0"]
    f2a --> f1c["fib 1"]:::bad
    f2a --> f0b["fib 0"]:::bad
    f3a --> f2c["fib 2"]:::bad
    f3a --> f1d["fib 1"]:::bad
    f2c --> f1e["fib 1"]:::bad
    f2c --> f0c["fib 0"]:::bad
classDef bad fill:#b71c1c,color:#fff,stroke:#7f0000
```

With memo or a table, each value is computed once:

```mermaid
flowchart LR
    d0["dp 0 = 0"] --> d1["dp 1 = 1"] --> d2["dp 2 = 1"] --> d3["dp 3 = 2"] --> d4["dp 4 = 3"] --> d5["dp 5 = 5"]:::ok
classDef ok fill:#2e7d32,color:#fff,stroke:#1b5e20
```

15 calls become 6 values. For `fib(20)` it is 21891 calls against 21 values.


```java
public class FibDp {
    static int calls = 0;

    static long slow(int n) {                  // O(2^n)
        calls++;
        if (n <= 1) return n;
        return slow(n - 1) + slow(n - 2);
    }

    static long memo(int n, long[] saved) {    // O(n)
        if (n <= 1) return n;
        if (saved[n] != 0) return saved[n];
        saved[n] = memo(n - 1, saved) + memo(n - 2, saved);
        return saved[n];
    }

    public static void main(String[] args) {
        System.out.println(slow(20) + " took " + calls + " calls");
        System.out.println(memo(20, new long[21]));
        long[] dp = new long[21];
        dp[1] = 1;
        for (int i = 2; i <= 20; i++) dp[i] = dp[i - 1] + dp[i - 2];
        System.out.println(dp[20]);
    }
}
```

Output:

```text
6765 took 21891 calls
6765
6765
```

**Climbing stairs** (1 or 2 steps at a time) uses the same formula: `ways[i] = ways[i-1] + ways[i-2]`.

## Problem 2: house robber
You cannot rob two neighbours. `dp[i]` = the most money from the first houses up to i.
At each house: **skip** it (`dp[i-1]`) or **rob** it (`dp[i-2] + a[i]`).

<!-- how-it-works -->
**How it works, step by step**

`a = {2, 7, 9, 3, 1}`:

| House | Money | Skip it (best up to previous) | Rob it (best two back + money) | Best | Choice |
|---|---|---|---|---|---|
| 0 | 2 | 0 | 0 + 2 = 2 | 2 | rob |
| 1 | 7 | 2 | 0 + 7 = 7 | 7 | rob |
| 2 | 9 | 7 | 2 + 9 = 11 | 11 | rob |
| 3 | 3 | 11 | 7 + 3 = 10 | 11 | skip |
| 4 | 1 | 11 | 11 + 1 = 12 | 12 | rob |

Best plan: rob houses 0, 2 and 4: 2 + 9 + 1 = 12.


```java
public class HouseRobber {
    public static void main(String[] args) {
        int[] a = {2, 7, 9, 3, 1};
        int prev2 = 0, prev1 = 0;               // only the last two answers are needed
        for (int money : a) {
            int best = Math.max(prev1, prev2 + money);
            prev2 = prev1;
            prev1 = best;
        }
        System.out.println(prev1);
    }
}
```

Output:

```text
12
```

## Problem 3: coin change (fewest coins)
`dp[x]` = the fewest coins needed to make x. Try each coin last: `dp[x] = dp[x - coin] + 1`.

<!-- how-it-works -->
**How it works, step by step**

coins `{1, 3, 4}`, amount 6. Fill `dp` from 0 upward:

| Amount x | Try each coin last | dp[x] (fewest) | One best way |
|---|---|---|---|
| 0 | base case | 0 | – |
| 1 | coin 1: dp[0] + 1 = 1 | 1 | 1 + make 0 |
| 2 | coin 1: dp[1] + 1 = 2 | 2 | 1 + make 1 |
| 3 | coin 1: dp[2] + 1 = 3; coin 3: dp[0] + 1 = 1 | 1 | 3 + make 0 |
| 4 | coin 1: dp[3] + 1 = 2; coin 3: dp[1] + 1 = 2; coin 4: dp[0] + 1 = 1 | 1 | 4 + make 0 |
| 5 | coin 1: dp[4] + 1 = 2; coin 3: dp[2] + 1 = 3; coin 4: dp[1] + 1 = 2 | 2 | 1 + make 4 |
| 6 | coin 1: dp[5] + 1 = 3; coin 3: dp[3] + 1 = 2; coin 4: dp[2] + 1 = 3 | 2 | 3 + make 3 |


```java
import java.util.Arrays;

public class CoinChange {
    public static void main(String[] args) {
        int[] coins = {1, 3, 4};
        int amount = 6;
        int[] dp = new int[amount + 1];
        Arrays.fill(dp, amount + 1);           // a value too big to be a real answer
        dp[0] = 0;
        for (int x = 1; x <= amount; x++) {
            for (int c : coins) {
                if (c <= x) dp[x] = Math.min(dp[x], dp[x - c] + 1);
            }
        }
        System.out.println(dp[amount] > amount ? -1 : dp[amount]);
    }
}
```

Output:

```text
2
```

Greedy would take 4 + 1 + 1 = 3 coins. DP finds 3 + 3 = 2 coins. This is a good example of greedy failing.

## Problem 4: 0/1 knapsack
Each item is either taken or left. `dp[w]` = the best value with capacity w.

<!-- how-it-works -->
**How it works, step by step**

Items (weight, value): (1, 1), (3, 4), (4, 5), (5, 7), capacity 7. The `dp` row after each item:

| After item | w=0 | w=1 | w=2 | w=3 | w=4 | w=5 | w=6 | w=7 |
|---|---|---|---|---|---|---|---|---|
| (no items) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| + item 0 (w 1, v 1) | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| + item 1 (w 3, v 4) | 0 | 1 | 1 | 4 | 5 | 5 | 5 | 5 |
| + item 2 (w 4, v 5) | 0 | 1 | 1 | 4 | 5 | 6 | 6 | 9 |
| + item 3 (w 5, v 7) | 0 | 1 | 1 | 4 | 5 | 7 | 8 | 9 |

Answer `dp[7] = 9`: take the items of weight 3 and 4 (values 4 + 5).


```java
public class Knapsack {
    public static void main(String[] args) {
        int[] weight = {1, 3, 4, 5}, value = {1, 4, 5, 7};
        int capacity = 7;
        int[] dp = new int[capacity + 1];
        for (int i = 0; i < weight.length; i++) {
            for (int w = capacity; w >= weight[i]; w--) {    // backwards: use each item only once
                dp[w] = Math.max(dp[w], dp[w - weight[i]] + value[i]);
            }
        }
        System.out.println(dp[capacity]);
    }
}
```

Output:

```text
9
```

## Problem 5: longest common subsequence (LCS)
A **subsequence** keeps the order but may skip letters. `dp[i][j]` = LCS of the first i letters of a and the first j letters of b.
- Last letters match → `1 + dp[i-1][j-1]`
- They don't match → the better of `dp[i-1][j]` and `dp[i][j-1]`

<!-- how-it-works -->
**How it works, step by step**

`a = "abcde"` down the side, `b = "ace"` across the top. **Bold ↖** cells are letter matches (1 + the diagonal); every other cell copies the bigger of up or left:

|  | (empty) | a | c | e |
|---|---|---|---|---|
| (empty) | 0 | 0 | 0 | 0 |
| a | 0 | **1** ↖ | 1 | 1 |
| b | 0 | 1 | 1 | 1 |
| c | 0 | 1 | **2** ↖ | 2 |
| d | 0 | 1 | 2 | 2 |
| e | 0 | 1 | 2 | **3** ↖ |

The matches spell the answer: a, c, e → length 3.


```java
public class Lcs {
    public static void main(String[] args) {
        String a = "abcde", b = "ace";
        int[][] dp = new int[a.length() + 1][b.length() + 1];
        for (int i = 1; i <= a.length(); i++) {
            for (int j = 1; j <= b.length(); j++) {
                if (a.charAt(i - 1) == b.charAt(j - 1)) dp[i][j] = 1 + dp[i - 1][j - 1];
                else dp[i][j] = Math.max(dp[i - 1][j], dp[i][j - 1]);
            }
        }
        System.out.println(dp[a.length()][b.length()]);
    }
}
```

Output:

```text
3
```

## Problem 6: longest increasing subsequence (LIS)
`dp[i]` = the longest one **ending** at i. Look at every smaller number before it. O(n²).

<!-- how-it-works -->
**How it works, step by step**

`a = {10, 9, 2, 5, 3, 7, 101, 18}`:

| i | a[i] | Smaller numbers before it | Best one to extend | dp[i] | Best |
|---|---|---|---|---|---|
| 0 | 10 | none | – | 1 | 1 |
| 1 | 9 | none | – | 1 | 1 |
| 2 | 2 | none | – | 1 | 1 |
| 3 | 5 | 2 | after 2 (dp 1) | 2 | 2 |
| 4 | 3 | 2 | after 2 (dp 1) | 2 | 2 |
| 5 | 7 | 2, 5, 3 | after 5 (dp 2) | 3 | 3 |
| 6 | 101 | 10, 9, 2, 5, 3, 7 | after 7 (dp 3) | 4 | 4 |
| 7 | 18 | 10, 9, 2, 5, 3, 7 | after 7 (dp 3) | 4 | 4 |

One longest one: 2, 3, 7, 18 (length 4).


```java
public class Lis {
    public static void main(String[] args) {
        int[] a = {10, 9, 2, 5, 3, 7, 101, 18};
        int[] dp = new int[a.length];
        int best = 0;
        for (int i = 0; i < a.length; i++) {
            dp[i] = 1;
            for (int j = 0; j < i; j++) {
                if (a[j] < a[i]) dp[i] = Math.max(dp[i], dp[j] + 1);
            }
            best = Math.max(best, dp[i]);
        }
        System.out.println(best);
    }
}
```

Output:

```text
4
```

## Try yourself
1. Count the paths in a 3 × 3 grid moving only right or down. *(`dp[i][j] = dp[i-1][j] + dp[i][j-1]`. Answer: 6)*
2. Can `{1, 5, 11, 5}` be split into two parts with equal sums? *(Knapsack with target = half of the total. Answer: yes)*
3. Number of ways to make 5 using coins `{1, 2, 5}`. *(Answer: 4)*

<!-- practice-link -->
**Next:** [Dynamic Programming: practice questions](14_dynamic_programming_practice.md), 23 LeetCode problems by level (Infosys/Accenture, Zoho, Google/Amazon).
