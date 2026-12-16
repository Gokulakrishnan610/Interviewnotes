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
