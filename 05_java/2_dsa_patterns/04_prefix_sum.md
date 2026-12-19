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

<!-- how-it-works -->
**How it works, step by step**

Each question uses two boxes of the prefix array, so it takes O(1).

```steps
0 3 4 8 9 14 ::  :: The prefix array: `prefix[i]` = sum of the first i numbers of `a = {3, 1, 4, 1, 5}`.
3 1 4 1 5 :: l=1 r=3 :: Question: sum of `a[1..3]` :: win=1..3
0 3 4 8 9 14 :: p[1]=1 p[4]=4 :: Answer: `prefix[4] − prefix[1]` = 9 − 3 = **6** :: g=1,4
3 1 4 1 5 :: l=0 r=4 :: Question: sum of `a[0..4]` :: win=0..4
0 3 4 8 9 14 :: p[0]=0 p[5]=5 :: Answer: `prefix[5] − prefix[0]` = 14 − 0 = **14** :: g=0,5
3 1 4 1 5 :: l=2 r=2 :: Question: sum of `a[2..2]` :: win=2..2
0 3 4 8 9 14 :: p[2]=2 p[3]=3 :: Answer: `prefix[3] − prefix[2]` = 8 − 4 = **4** :: g=2,3
```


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

<!-- how-it-works -->
**How it works, step by step**

`a = {1, 2, 3}`, k = 3:

We remember every running sum seen so far (starting with 0).

```steps
1 2 3 :: i=0 :: Running sum 1. Need 1 − 3 = -2: not among the sums seen {0}. count = 0 :: win=0..0
1 2 3 :: i=1 :: Running sum 3. Need 3 − 3 = 0, seen before → the green part `a[0..1]` adds up to 3. count = 1 :: g=0..1
1 2 3 :: i=2 :: Running sum 6. Need 6 − 3 = 3, seen before → the green part `a[2..2]` adds up to 3. count = 2 :: g=2..2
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

<!-- how-it-works -->
**How it works, step by step**

`a = {1, 7, 3, 6, 5, 6}`:

Blue = left of i, orange = right of i. Total = 28.

```steps
1 7 3 6 5 6 :: i=0 :: left sum 0, right sum 28 − 0 − 1 = 27: not equal. :: o=1..5
1 7 3 6 5 6 :: i=1 :: left sum 1, right sum 28 − 1 − 7 = 20: not equal. :: b=0..0 o=2..5
1 7 3 6 5 6 :: i=2 :: left sum 8, right sum 28 − 8 − 3 = 17: not equal. :: b=0..1 o=3..5
1 7 3 6 5 6 :: i=3 :: left 11 = right 11: **index 3** is the answer. :: b=0..2 g=3 o=4..5
```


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

<!-- how-it-works -->
**How it works, step by step**

`a = {1, 2, 3, 4}`:

Blue = numbers on the left of i, orange = on the right. Pass 1 stores the blue product, pass 2 multiplies in the orange one.

```steps
1 2 3 4 :: i=0 :: left product 1 × right product 24 = **24** :: o=1..3
1 2 3 4 :: i=1 :: left product 1 × right product 12 = **12** :: b=0..0 o=2..3
1 2 3 4 :: i=2 :: left product 2 × right product 4 = **8** :: b=0..1 o=3..3
1 2 3 4 :: i=3 :: left product 6 × right product 1 = **6** :: b=0..2
```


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

<!-- practice-link -->
**Next:** [Prefix Sum: practice questions](04_prefix_sum_practice.md), 12 LeetCode problems by level (Infosys/Accenture, Zoho, Google/Amazon).
