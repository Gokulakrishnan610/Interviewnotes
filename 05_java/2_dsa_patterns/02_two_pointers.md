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

<!-- how-it-works -->
**How it works, step by step**

`a = {1, 3, 4, 6, 8, 11}`, target 10:

```steps
1 3 4 6 8 11 :: L=0 R=5 :: 1 + 11 = 12 > 10: too big, **R moves left** (smaller number).
1 3 4 6 8 11 :: L=0 R=4 :: 1 + 8 = 9 < 10: too small, **L moves right** (bigger number).
1 3 4 6 8 11 :: L=1 R=4 :: 3 + 8 = 11 > 10: too big, **R moves left** (smaller number).
1 3 4 6 8 11 :: L=1 R=3 :: 3 + 6 = 9 < 10: too small, **L moves right** (bigger number).
1 3 4 6 8 11 :: L=2 R=3 :: 4 + 6 = **10**: found, print it. Move both. :: g=2,3
1 3 4 6 8 11 :: L=3 R=2 :: L has passed R: every pair has been considered. Stop. :: dim=0..5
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

<!-- how-it-works -->
**How it works, step by step**

`a = {1, 1, 2, 2, 2, 3}`:

Green = the unique part found so far.

```steps
1 1 2 2 2 3 :: slow=0 :: Start: `a[0]` is the first unique value. :: g=0
1 1 2 2 2 3 :: slow=0 fast=1 :: `a[fast]` = 1 equals `a[slow]`: duplicate, skip. :: g=0..0
1 2 2 2 2 3 :: slow=1 fast=2 :: `a[fast]` = 2 is new: slow moves to 1 and gets 2. :: g=0..1
1 2 2 2 2 3 :: slow=1 fast=3 :: `a[fast]` = 2 equals `a[slow]`: duplicate, skip. :: g=0..1
1 2 2 2 2 3 :: slow=1 fast=4 :: `a[fast]` = 2 equals `a[slow]`: duplicate, skip. :: g=0..1
1 2 3 2 2 3 :: slow=2 fast=5 :: `a[fast]` = 3 is new: slow moves to 2 and gets 3. :: g=0..2
1 2 3 2 2 3 :: slow=2 :: Done. The green part `0..2` is the answer: 1 2 3 :: g=0..2 dim=3..5
```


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

<!-- how-it-works -->
**How it works, step by step**

`h = {1, 8, 6, 2, 5, 4, 8, 3, 7}`:

The values are wall heights; the shaded part is the water between the two walls.

```steps
1 8 6 2 5 4 8 3 7 :: L=0 R=8 :: width 8 × shorter 1 = 8, best 8. The left wall is shorter: **L moves**. :: win=0..8
1 8 6 2 5 4 8 3 7 :: L=1 R=8 :: width 7 × shorter 7 = 49, best 49. The right wall is shorter or equal: **R moves**. :: win=1..8
1 8 6 2 5 4 8 3 7 :: L=1 R=7 :: width 6 × shorter 3 = 18, best 49. The right wall is shorter or equal: **R moves**. :: win=1..7
1 8 6 2 5 4 8 3 7 :: L=1 R=6 :: width 5 × shorter 8 = 40, best 49. The right wall is shorter or equal: **R moves**. :: win=1..6
1 8 6 2 5 4 8 3 7 :: L=1 R=5 :: width 4 × shorter 4 = 16, best 49. The right wall is shorter or equal: **R moves**. :: win=1..5
1 8 6 2 5 4 8 3 7 :: L=1 R=4 :: width 3 × shorter 5 = 15, best 49. The right wall is shorter or equal: **R moves**. :: win=1..4
1 8 6 2 5 4 8 3 7 :: L=1 R=3 :: width 2 × shorter 2 = 4, best 49. The right wall is shorter or equal: **R moves**. :: win=1..3
1 8 6 2 5 4 8 3 7 :: L=1 R=2 :: width 1 × shorter 6 = 6, best 49. The right wall is shorter or equal: **R moves**. :: win=1..2
```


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

<!-- how-it-works -->
**How it works, step by step**

After sorting: `[-4, -1, -1, 0, 1, 2]`. Fix `i`, then L and R look for a sum of 0:

Sorted array. Blue = the fixed first number `i`; L and R search the rest.

```steps
-4 -1 -1 0 1 2 :: i=0 L=1 R=5 :: -4 + -1 + 2 = -3 < 0: L moves right. :: b=0
-4 -1 -1 0 1 2 :: i=0 L=2 R=5 :: -4 + -1 + 2 = -3 < 0: L moves right. :: b=0
-4 -1 -1 0 1 2 :: i=0 L=3 R=5 :: -4 + 0 + 2 = -2 < 0: L moves right. :: b=0
-4 -1 -1 0 1 2 :: i=0 L=4 R=5 :: -4 + 1 + 2 = -1 < 0: L moves right. :: b=0
-4 -1 -1 0 1 2 :: i=1 L=2 R=5 :: -1 + -1 + 2 = **0**: print it, skip repeats, move both. :: g=1,2,5
-4 -1 -1 0 1 2 :: i=1 L=3 R=4 :: -1 + 0 + 1 = **0**: print it, skip repeats, move both. :: g=1,3,4
-4 -1 -1 0 1 2 :: i=2 :: `a[i]` = -1 is the same first number as before: skip it. :: dim=2
-4 -1 -1 0 1 2 :: i=3 L=4 R=5 :: 0 + 1 + 2 = 3 > 0: R moves left. :: b=3
```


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

<!-- how-it-works -->
**How it works, step by step**

`a = {2, 0, 2, 1, 1, 0}`:

Green = 0s (before `lo`), blue = 1s (`lo` to `mid − 1`), orange = 2s (after `hi`), white = not checked yet.

```steps
2 0 2 1 1 0 :: lo=0 mid=0 hi=5 :: `a[mid]` = 2: swap with `hi`, hi--. mid stays: the value swapped in is not checked yet.
0 0 2 1 1 2 :: lo=0 mid=0 hi=4 :: `a[mid]` = 0: swap with `lo`, then lo++ and mid++. :: o=5..5
0 0 2 1 1 2 :: lo=1 mid=1 hi=4 :: `a[mid]` = 0: swap with `lo`, then lo++ and mid++. :: g=0..0 o=5..5
0 0 2 1 1 2 :: lo=2 mid=2 hi=4 :: `a[mid]` = 2: swap with `hi`, hi--. mid stays: the value swapped in is not checked yet. :: g=0..1 o=5..5
0 0 1 1 2 2 :: lo=2 mid=2 hi=3 :: `a[mid]` = 1: already in the middle part, mid++. :: g=0..1 o=4..5
0 0 1 1 2 2 :: lo=2 mid=3 hi=3 :: `a[mid]` = 1: already in the middle part, mid++. :: g=0..1 b=2..2 o=4..5
0 0 1 1 2 2 :: lo=2 mid=4 hi=3 :: mid has passed hi: nothing is left unchecked. Sorted. :: g=0..1 b=2..3 o=4..5
```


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

<!-- practice-link -->
**Next:** [Two Pointers: practice questions](02_two_pointers_practice.md), 16 LeetCode problems by level (Infosys/Accenture, Zoho, Google/Amazon).
