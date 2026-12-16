# 06 – Binary Search Patterns

Basic binary search is in Core Java file 17. Here are its other uses.

**Use it when:** the data is sorted, **or** the answer follows a "no no no yes yes yes" order.

## Problem 1: first and last position
When you find the target, **save it and keep searching** on one side.

```java
public class FirstLast {
    static int find(int[] a, int target, boolean first) {
        int l = 0, r = a.length - 1, ans = -1;
        while (l <= r) {
            int mid = l + (r - l) / 2;
            if (a[mid] == target) {
                ans = mid;
                if (first) r = mid - 1;     // look further left
                else l = mid + 1;           // look further right
            } else if (a[mid] < target) l = mid + 1;
            else r = mid - 1;
        }
        return ans;
    }

    public static void main(String[] args) {
        int[] a = {5, 7, 7, 8, 8, 8, 10};
        int f = find(a, 8, true), l = find(a, 8, false);
        System.out.println(f + " " + l + " count=" + (l - f + 1));
    }
}
```

Output:

```text
3 5 count=3
```

## Problem 2: search in a rotated sorted array
`[4 5 6 7 0 1 2]` was sorted, then rotated. **One half is always sorted.** Check whether the target is inside that half.

```java
public class RotatedSearch {
    static int search(int[] a, int target) {
        int l = 0, r = a.length - 1;
        while (l <= r) {
            int mid = l + (r - l) / 2;
            if (a[mid] == target) return mid;
            if (a[l] <= a[mid]) {                             // the left half is sorted
                if (a[l] <= target && target < a[mid]) r = mid - 1;
                else l = mid + 1;
            } else {                                          // the right half is sorted
                if (a[mid] < target && target <= a[r]) l = mid + 1;
                else r = mid - 1;
            }
        }
        return -1;
    }

    public static void main(String[] args) {
        int[] a = {4, 5, 6, 7, 0, 1, 2};
        System.out.println(search(a, 0) + " " + search(a, 3));
    }
}
```

Output:

```text
4 -1
```

## Problem 3: binary search on the answer (Koko eating bananas)
**Problem:** piles `{3, 6, 7, 11}` and 8 hours. She eats `speed` bananas an hour, from one pile at a time. Find the smallest speed that finishes in time.

**Idea:** if speed 5 works, every higher speed works too. So binary search the **speed**, not the array.

```
speed:   1  2  3  4  5  6 ...
works?   no no no yes yes yes
                  ↑ the first yes is the answer
```

```java
public class Koko {
    static long hours(int[] piles, int speed) {
        long h = 0;
        for (int p : piles) h += (p + speed - 1) / speed;    // division rounded up
        return h;
    }

    public static void main(String[] args) {
        int[] piles = {3, 6, 7, 11};
        int limit = 8, l = 1, r = 11;       // r = largest pile
        while (l < r) {
            int mid = l + (r - l) / 2;
            if (hours(piles, mid) <= limit) r = mid;     // works: maybe a smaller one works too
            else l = mid + 1;
        }
        System.out.println(l);
    }
}
```

Output:

```text
4
```

## Problem 4: integer square root

```java
public class SquareRoot {
    public static void main(String[] args) {
        int n = 27, l = 0, r = n, ans = 0;
        while (l <= r) {
            int mid = l + (r - l) / 2;
            if ((long) mid * mid <= n) {
                ans = mid;
                l = mid + 1;
            } else r = mid - 1;
        }
        System.out.println(ans);
    }
}
```

Output:

```text
5
```

## Try yourself
1. Find where 6 should be inserted in `{1, 3, 5, 7}`. *(Answer: index 3)*
2. Find the smallest element in a rotated sorted array.
3. Find any peak element (bigger than its neighbours) in O(log n).
