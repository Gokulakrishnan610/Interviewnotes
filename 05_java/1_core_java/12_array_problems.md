# 12 – Array Problems (Brute Force)

The aim here is to **solve them correctly with simple loops**. Part 2 shows faster ways for some of them.

## The brute-force toolkit

| Task | Loops | Time |
|---|---|---|
| Check every element | 1 loop | O(n) |
| Check every **pair** | `i`, then `j = i + 1` | O(n²) |
| Check every **subarray** | start `i`, end `j = i`, keep a running sum | O(n²) |
| Check every **triplet** | `i`, `j`, `k` | O(n³) |

A **subarray** is a continuous part. `[2, 3]` is a subarray of `[1, 2, 3]`, but `[1, 3]` is not.

## 1. Two sum: find a pair with a given sum

```java
public class TwoSumBrute {
    public static void main(String[] args) {
        int[] a = {2, 7, 11, 15};
        int target = 18;
        for (int i = 0; i < a.length; i++) {
            for (int j = i + 1; j < a.length; j++) {    // i + 1: never pair an element with itself
                if (a[i] + a[j] == target) {
                    System.out.println(i + " " + j);
                }
            }
        }
    }
}
```

Output:

```text
1 2
```

## 2. Print all subarrays and find the maximum sum

```java
public class MaxSubarrayBrute {
    public static void main(String[] args) {
        int[] a = {-2, 3, 4, -1};
        int best = a[0];
        for (int i = 0; i < a.length; i++) {
            int sum = 0;
            for (int j = i; j < a.length; j++) {
                sum += a[j];                         // extend the subarray by one element
                System.out.print(sum + " ");
                if (sum > best) best = sum;
            }
            System.out.println();
        }
        System.out.println("max = " + best);
    }
}
```

Output:

```text
-2 1 5 4
3 7 6
4 3
-1
max = 7
```

Each number is the sum of one subarray. Row 1 is for the ones starting at index 0.

## 3. Count how often each element appears
A `seen` array avoids counting the same value twice.

```java
public class Frequency {
    public static void main(String[] args) {
        int[] a = {1, 2, 2, 3, 1, 2};
        boolean[] seen = new boolean[a.length];
        for (int i = 0; i < a.length; i++) {
            if (seen[i]) continue;
            int count = 1;
            for (int j = i + 1; j < a.length; j++) {
                if (a[j] == a[i]) {
                    count++;
                    seen[j] = true;
                }
            }
            System.out.println(a[i] + " -> " + count);
        }
    }
}
```

Output:

```text
1 -> 2
2 -> 3
3 -> 1
```

## 4. Move all zeros to the end (keep the order)
Keep `pos`, the place where the next non-zero number goes.

```java
import java.util.Arrays;

public class MoveZeros {
    public static void main(String[] args) {
        int[] a = {0, 1, 0, 3, 12};
        int pos = 0;
        for (int x : a) {
            if (x != 0) a[pos++] = x;       // write, then move pos
        }
        while (pos < a.length) a[pos++] = 0;
        System.out.println(Arrays.toString(a));
    }
}
```

Output:

```text
[1, 3, 12, 0, 0]
```

## 5. Rotate right by k
`[1 2 3 4 5]` with k = 2 becomes `[4 5 1 2 3]`. The element at `i` moves to `(i + k) % n`.

```java
import java.util.Arrays;

public class RotateArray {
    public static void main(String[] args) {
        int[] a = {1, 2, 3, 4, 5};
        int k = 2, n = a.length;
        int[] b = new int[n];
        for (int i = 0; i < n; i++) {
            b[(i + k) % n] = a[i];          // % n wraps around to the start
        }
        System.out.println(Arrays.toString(b));
    }
}
```

Output:

```text
[4, 5, 1, 2, 3]
```

## 6. Find the missing number from 1 to n
Expected sum minus the actual sum.

```java
public class MissingNumber {
    public static void main(String[] args) {
        int[] a = {1, 2, 4, 5};
        int n = 5;
        int expected = n * (n + 1) / 2;
        int actual = 0;
        for (int x : a) actual += x;
        System.out.println(expected - actual);
    }
}
```

Output:

```text
3
```

## 7. Leaders: elements greater than everything on their right
Walk from the **right** and keep the largest value seen.

```java
public class Leaders {
    public static void main(String[] args) {
        int[] a = {16, 17, 4, 3, 5, 2};
        int max = Integer.MIN_VALUE;
        String result = "";
        for (int i = a.length - 1; i >= 0; i--) {
            if (a[i] > max) {
                max = a[i];
                result = a[i] + " " + result;      // add in front to keep the original order
            }
        }
        System.out.println(result);
    }
}
```

Output:

```text
17 5 2
```

## 8. Merge two sorted arrays
Compare the front elements and take the smaller one.

```java
import java.util.Arrays;

public class MergeSorted {
    public static void main(String[] args) {
        int[] a = {1, 4, 7}, b = {2, 3, 9, 10};
        int[] c = new int[a.length + b.length];
        int i = 0, j = 0, k = 0;
        while (i < a.length && j < b.length) {
            if (a[i] <= b[j]) c[k++] = a[i++];
            else c[k++] = b[j++];
        }
        while (i < a.length) c[k++] = a[i++];    // leftovers from a
        while (j < b.length) c[k++] = b[j++];    // leftovers from b
        System.out.println(Arrays.toString(c));
    }
}
```

Output:

```text
[1, 2, 3, 4, 7, 9, 10]
```

## 9. Alternate max and min
Print the largest, smallest, second largest, second smallest and so on.

```java
import java.util.Arrays;

public class AlternateMaxMin {
    public static void main(String[] args) {
        int[] a = {5, 1, 4, 2, 3};
        Arrays.sort(a);
        int left = 0, right = a.length - 1;
        while (left <= right) {
            System.out.print(a[right--] + " ");
            if (left <= right) System.out.print(a[left++] + " ");   // avoid printing the middle twice
        }
        System.out.println();
    }
}
```

Output:

```text
5 1 4 2 3
```

## Try yourself
1. Remove duplicates from `{1, 1, 2, 3, 3}`. *(Answer: 1 2 3)*
2. Find the common elements of two arrays.
3. Count the subarrays with sum 5 in `{1, 4, 5, 0}`. *(Answer: 3)*
4. Replace each element with the product of all the others. *(For `{1, 2, 3, 4}` the answer is `{24, 12, 8, 6}`)*
