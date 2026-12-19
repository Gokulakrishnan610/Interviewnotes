# 07 – Kadane, Greedy and Intervals

**Greedy** means: take the best choice right now and never go back. It is fast, but it works only when the local best leads to the overall best.

## Problem 1: maximum subarray sum (Kadane's algorithm)
**Brute force:** all subarrays, O(n²).

**Idea:** at each element, either **extend** the old subarray or **start fresh**. If the old sum is negative, it only hurts, so start fresh.

```
a        -2   1  -3   4  -1   2   1  -5   4
current  -2   1  -2   4   3   5   6   1   5
best     -2   1   1   4   4   5   6   6   6      answer 6 = [4 -1 2 1]
```

<!-- how-it-works -->
**How it works, step by step**

Shaded = the subarray that `current` is the sum of.

```steps
-2 1 -3 4 -1 2 1 -5 4 :: i=0 :: Start: current = -2, best = -2 :: win=0..0
-2 1 -3 4 -1 2 1 -5 4 :: i=1 :: start fresh (the old part was negative): current = 1, best = 1 :: win=1..1
-2 1 -3 4 -1 2 1 -5 4 :: i=2 :: extend: current = -2, best = 1 :: win=1..2
-2 1 -3 4 -1 2 1 -5 4 :: i=3 :: start fresh (the old part was negative): current = 4, best = 4 :: win=3..3
-2 1 -3 4 -1 2 1 -5 4 :: i=4 :: extend: current = 3, best = 4 :: win=3..4
-2 1 -3 4 -1 2 1 -5 4 :: i=5 :: extend: current = 5, best = 5 :: win=3..5
-2 1 -3 4 -1 2 1 -5 4 :: i=6 :: extend: current = 6, best = 6 :: win=3..6
-2 1 -3 4 -1 2 1 -5 4 :: i=7 :: extend: current = 1, best = 6 :: win=3..7
-2 1 -3 4 -1 2 1 -5 4 :: i=8 :: extend: current = 5, best = 6 :: win=3..8
-2 1 -3 4 -1 2 1 -5 4 ::  :: Best subarray `[4, -1, 2, 1]` = **6** :: g=3..6
```


```java
public class Kadane {
    public static void main(String[] args) {
        int[] a = {-2, 1, -3, 4, -1, 2, 1, -5, 4};
        int current = a[0], best = a[0];
        for (int i = 1; i < a.length; i++) {
            current = Math.max(a[i], current + a[i]);    // start fresh or extend
            best = Math.max(best, current);
        }
        System.out.println(best);
    }
}
```

Output:

```text
6
```

## Problem 2: best time to buy and sell a stock (one time)
Remember the cheapest price so far. Try selling each day.

<!-- how-it-works -->
**How it works, step by step**

`price = {7, 1, 5, 3, 6, 4}`:

Blue = the cheapest day so far (the day to buy).

```steps
7 1 5 3 6 4 :: buy/today=0 :: Cheapest so far 7. Sell today at 7 → profit 0. Best 0. :: b=0 dim=1..5
7 1 5 3 6 4 :: buy/today=1 :: Cheapest so far 1. Sell today at 1 → profit 0. Best 0. :: b=1 dim=2..5
7 1 5 3 6 4 :: buy=1 today=2 :: Cheapest so far 1. Sell today at 5 → profit 4. Best 4. :: b=1 dim=3..5
7 1 5 3 6 4 :: buy=1 today=3 :: Cheapest so far 1. Sell today at 3 → profit 2. Best 4. :: b=1 dim=4..5
7 1 5 3 6 4 :: buy=1 today=4 :: Cheapest so far 1. Sell today at 6 → profit 5. Best 5. :: b=1 dim=5..5
7 1 5 3 6 4 :: buy=1 today=5 :: Cheapest so far 1. Sell today at 4 → profit 3. Best 5. :: b=1
```


```java
public class StockProfit {
    public static void main(String[] args) {
        int[] price = {7, 1, 5, 3, 6, 4};
        int cheapest = price[0], profit = 0;
        for (int p : price) {
            cheapest = Math.min(cheapest, p);
            profit = Math.max(profit, p - cheapest);
        }
        System.out.println(profit);
    }
}
```

Output:

```text
5
```

## Problem 3: merge overlapping intervals
Sort by start. If the next one starts before the current one ends, they overlap, so extend the end.

```
[1,3] [2,6]  → 2 <= 3, overlap → [1,6]
[8,10]       → 8 > 6, separate
```

<!-- how-it-works -->
**How it works, step by step**

```mermaid
flowchart LR
    A["1, 3"] -- "2 ≤ 3 : overlap" --> M["1, 6"]:::ok
    B["2, 6"] --> M
    M -- "8 > 6 : gap" --> C["8, 10"]:::ok
    C -- "15 > 10 : gap" --> D["15, 18"]:::ok
classDef ok fill:#2e7d32,color:#fff,stroke:#1b5e20
```

After sorting by start: `[1,3] [2,6] [8,10] [15,18]`.

| Next (sorted by start) | Decision | Current | Saved |
|---|---|---|---|
| `[1, 3]` | first interval | `[1, 3]` |  |
| `[2, 6]` | starts at 2 ≤ end 3: overlap, extend | `[1, 6]` |  |
| `[8, 10]` | starts at 8 > end 6: save current, start new | `[8, 10]` | `[1, 6]` |
| `[15, 18]` | starts at 15 > end 10: save current, start new | `[15, 18]` | `[1, 6]` `[8, 10]` |
| (end) | save the last one |  | `[1, 6]` `[8, 10]` `[15, 18]` |


```java
import java.util.ArrayList;
import java.util.Arrays;

public class MergeIntervals {
    public static void main(String[] args) {
        int[][] a = {{8, 10}, {1, 3}, {2, 6}, {15, 18}};
        Arrays.sort(a, (x, y) -> Integer.compare(x[0], y[0]));
        ArrayList<int[]> result = new ArrayList<>();
        int[] current = a[0];
        for (int i = 1; i < a.length; i++) {
            if (a[i][0] <= current[1]) {
                current[1] = Math.max(current[1], a[i][1]);
            } else {
                result.add(current);
                current = a[i];
            }
        }
        result.add(current);                 // don't forget the last one
        for (int[] r : result) System.out.print(Arrays.toString(r) + " ");
        System.out.println();
    }
}
```

Output:

```text
[1, 6] [8, 10] [15, 18]
```

## Problem 4: the most meetings in one room
Always pick the meeting that **ends first**. It leaves the most time for the others.

<!-- how-it-works -->
**How it works, step by step**

Meetings sorted by end time. Take a meeting only if it starts after the last chosen one ends:

| Meeting (sorted by end) | Starts after last end? | Decision | Last end | Count |
|---|---|---|---|---|
| `[1, 2]` | 1 > -1 | take | 2 | 1 |
| `[3, 4]` | 3 > 2 | take | 4 | 2 |
| `[0, 6]` | 0 ≤ 4 | skip (clashes) | 4 | 2 |
| `[5, 7]` | 5 > 4 | take | 7 | 3 |
| `[8, 9]` | 8 > 7 | take | 9 | 4 |
| `[5, 9]` | 5 ≤ 9 | skip (clashes) | 9 | 4 |


```java
import java.util.Arrays;

public class MaxMeetings {
    public static void main(String[] args) {
        int[][] m = {{1, 2}, {3, 4}, {0, 6}, {5, 7}, {8, 9}, {5, 9}};
        Arrays.sort(m, (x, y) -> Integer.compare(x[1], y[1]));
        int count = 0, lastEnd = -1;
        for (int[] x : m) {
            if (x[0] > lastEnd) {
                count++;
                lastEnd = x[1];
            }
        }
        System.out.println(count);
    }
}
```

Output:

```text
4
```

## Try yourself
1. Jump game: can you reach the end of `{2, 3, 1, 1, 4}`, where each value is the longest jump from there? *(Track the farthest index. Answer: yes)*
2. Stock profit when you may buy and sell many times. *(Add every rise. For `{7,1,5,3,6,4}` the answer is 7)*

<!-- practice-link -->
**Next:** [Kadane, Greedy and Intervals: practice questions](07_kadane_greedy_intervals_practice.md), 16 LeetCode problems by level (Infosys/Accenture, Zoho, Google/Amazon).
