# 04 – Prefix Sum

**Idea:** calculate running totals once. Then any range sum takes O(1).

```
index     0   1   2   3   4
a         3   1   4   1   5
prefix 0  3   4   8   9   14        prefix[i] = sum of the first i elements

sum from l to r = prefix[r + 1] - prefix[l]
sum(1..3) = prefix[4] - prefix[1] = 9 - 3 = 6    (1 + 4 + 1)
```

## Problem 1: many range-sum questions

```java
public class RangeSum {
    public static void main(String[] args) {
        int[] a = {3, 1, 4, 1, 5};
        int[] prefix = new int[a.length + 1];
        for (int i = 0; i < a.length; i++) prefix[i + 1] = prefix[i] + a[i];

        int[][] queries = {{1, 3}, {0, 4}, {2, 2}};
        for (int[] q : queries) {
            System.out.println(prefix[q[1] + 1] - prefix[q[0]]);
        }
    }
}
```

Output:

```text
6
14
4
```

## Problem 2: count the subarrays with sum k (negatives allowed)
**Brute force:** every start and end, O(n²).

**Better:** if `currentSum - k` appeared earlier as a running total, then the part between them adds up to k. Store the running totals in a HashMap.

```
a = [1 2 3], k = 3
running 1: need -2 → 0 times
running 3: need  0 → 1 time   [1 2]
running 6: need  3 → 1 time   [3]       total = 2
```

```java
import java.util.HashMap;

public class SubarraySumK {
    public static void main(String[] args) {
        int[] a = {1, 2, 3};
        int k = 3, sum = 0, count = 0;
        HashMap<Integer, Integer> seen = new HashMap<>();
        seen.put(0, 1);                      // the empty start: for subarrays starting at index 0
        for (int x : a) {
            sum += x;
            count += seen.getOrDefault(sum - k, 0);
            seen.put(sum, seen.getOrDefault(sum, 0) + 1);
        }
        System.out.println(count);
    }
}
```

Output:

```text
2
```

## Problem 3: equilibrium index (left sum = right sum)

```java
public class Equilibrium {
    public static void main(String[] args) {
        int[] a = {1, 7, 3, 6, 5, 6};
        int total = 0, left = 0;
        for (int x : a) total += x;
        for (int i = 0; i < a.length; i++) {
            int right = total - left - a[i];
            if (left == right) {
                System.out.println("index " + i);
                break;
            }
            left += a[i];
        }
    }
}
```

Output:

```text
index 3
```

## Problem 4: product of everything except itself, without division
Answer at i = (product of everything on the left) × (product of everything on the right).

```java
import java.util.Arrays;

public class ProductExceptSelf {
    public static void main(String[] args) {
        int[] a = {1, 2, 3, 4};
        int n = a.length;
        int[] ans = new int[n];
        int left = 1;
        for (int i = 0; i < n; i++) {
            ans[i] = left;
            left *= a[i];
        }
        int right = 1;
        for (int i = n - 1; i >= 0; i--) {
            ans[i] *= right;
            right *= a[i];
        }
        System.out.println(Arrays.toString(ans));
    }
}
```

Output:

```text
[24, 12, 8, 6]
```

## Try yourself
1. Longest subarray with an equal number of 0s and 1s. *(Change 0 to -1 and find the longest subarray with sum 0. For `{0,1,0,1,1}` the answer is 4)*
2. Is there a subarray with sum 0 in `{4, 2, -3, 1, 6}`? *(A repeated running total means yes.)*
