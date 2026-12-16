# 02 – Two Pointers

**Idea:** use two indexes and move them cleverly, instead of checking every pair. O(n²) becomes O(n).

| Type | Movement | Used for |
|---|---|---|
| Opposite ends | `left →   ← right` | Sorted pair sum, palindrome, reverse |
| Same direction | `slow →  fast →→` | Remove duplicates, move zeros |

## Template

```java
int left = 0, right = n - 1;
while (left < right) {
    // check a[left] and a[right]
    // then move left++ or right--
}
```

## Problem 1: pair with a given sum in a sorted array
**Brute force:** two loops, O(n²).

**Better:** sum too small → move `left` to get a bigger number. Sum too big → move `right` to get a smaller one.

```
[1 3 4 6 9]  target 10
 L       R    1+9 = 10  found
```

```java
public class PairSum {
    public static void main(String[] args) {
        int[] a = {1, 3, 4, 6, 8, 11};
        int target = 10, l = 0, r = a.length - 1;
        while (l < r) {
            int sum = a[l] + a[r];
            if (sum == target) {
                System.out.println(a[l] + " + " + a[r]);
                l++;
                r--;
            } else if (sum < target) l++;
            else r--;
        }
    }
}
```

Output:

```text
4 + 6
```

**Why is it safe to drop a number?** If `a[l] + a[r]` is too small with the largest available `a[r]`, then `a[l]` cannot work with anything else either.

## Problem 2: remove duplicates from a sorted array
`slow` marks the last unique element. `fast` explores.

```java
public class RemoveDuplicates {
    public static void main(String[] args) {
        int[] a = {1, 1, 2, 2, 2, 3};
        int slow = 0;
        for (int fast = 1; fast < a.length; fast++) {
            if (a[fast] != a[slow]) {
                slow++;
                a[slow] = a[fast];
            }
        }
        for (int i = 0; i <= slow; i++) System.out.print(a[i] + " ");
        System.out.println();
    }
}
```

Output:

```text
1 2 3
```

## Problem 3: container with most water
Choose two walls to hold the most water. `area = width × shorter wall`.

**Idea:** start with the widest. Move the **shorter** wall, because keeping it can never give more water at a smaller width.

```java
public class Container {
    public static void main(String[] args) {
        int[] h = {1, 8, 6, 2, 5, 4, 8, 3, 7};
        int l = 0, r = h.length - 1, best = 0;
        while (l < r) {
            int area = (r - l) * Math.min(h[l], h[r]);
            best = Math.max(best, area);
            if (h[l] < h[r]) l++;
            else r--;
        }
        System.out.println(best);
    }
}
```

Output:

```text
49
```

## Problem 4: three numbers that add up to 0
Sort, fix one number, then use two pointers for the other two. O(n³) becomes O(n²).

```java
import java.util.Arrays;

public class ThreeSum {
    public static void main(String[] args) {
        int[] a = {-1, 0, 1, 2, -1, -4};
        Arrays.sort(a);
        for (int i = 0; i < a.length - 2; i++) {
            if (i > 0 && a[i] == a[i - 1]) continue;       // skip the same first number
            int l = i + 1, r = a.length - 1;
            while (l < r) {
                int sum = a[i] + a[l] + a[r];
                if (sum < 0) l++;
                else if (sum > 0) r--;
                else {
                    System.out.println(a[i] + " " + a[l] + " " + a[r]);
                    l++;
                    r--;
                    while (l < r && a[l] == a[l - 1]) l++;  // skip repeated answers
                }
            }
        }
    }
}
```

Output:

```text
-1 -1 2
-1 0 1
```

## Problem 5: sort an array of 0s, 1s and 2s in one pass (Dutch flag)
0s go to the left, 2s go to the right, and 1s stay in the middle.

```java
import java.util.Arrays;

public class SortColors {
    static void swap(int[] a, int i, int j) {
        int t = a[i];
        a[i] = a[j];
        a[j] = t;
    }

    public static void main(String[] args) {
        int[] a = {2, 0, 2, 1, 1, 0};
        int low = 0, mid = 0, high = a.length - 1;
        while (mid <= high) {
            if (a[mid] == 0) swap(a, low++, mid++);
            else if (a[mid] == 1) mid++;
            else swap(a, mid, high--);       // don't move mid: the new value isn't checked yet
        }
        System.out.println(Arrays.toString(a));
    }
}
```

Output:

```text
[0, 0, 1, 1, 2, 2]
```

## Try yourself
1. Check whether a string is a palindrome, ignoring spaces and symbols.
2. Squares of a sorted array, in sorted order: `{-4, -1, 0, 3, 10}`. *(The biggest square is at one of the ends. Answer: 0 1 9 16 100)*
3. Trapping rain water for `{0,1,0,2,1,0,1,3,2,1,2,1}`. *(Answer: 6)*
