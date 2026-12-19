# 06 – Binary Search Patterns

Basic binary search is in Core Java file 17. Here are its other uses.

**Use it when:** the data is sorted, **or** the answer follows a "no no no yes yes yes" order.

## Problem 1: first and last position
When you find the target, **save it and keep searching** on one side.

<!-- how-it-works -->
**How it works, step by step**

`a = {5, 7, 7, 8, 8, 8, 10}`, target 8. Two searches: after a hit, one keeps going left and the other keeps going right:

Faded boxes are outside the range still being searched.

```steps
5 7 7 8 8 8 10 :: l=0 mid=3 r=6 :: **First 8:** `a[mid]` = 8: save 3, keep looking left. :: g=3
5 7 7 8 8 8 10 :: l=0 mid=1 r=2 :: **First 8:** `a[mid]` = 7 < 8: go right. :: dim=3,4,5,6
5 7 7 8 8 8 10 :: l=2 mid=2 r=2 :: **First 8:** `a[mid]` = 7 < 8: go right. :: dim=0,1,3,4,5,6
5 7 7 8 8 8 10 :: l=3 r=2 :: **First 8:** l > r, stop. Answer 3. :: g=3 dim=0,1,2,4,5,6
5 7 7 8 8 8 10 :: l=0 mid=3 r=6 :: **Last 8:** `a[mid]` = 8: save 3, keep looking right. :: g=3
5 7 7 8 8 8 10 :: l=4 mid=5 r=6 :: **Last 8:** `a[mid]` = 8: save 5, keep looking right. :: g=5 dim=0,1,2,3
5 7 7 8 8 8 10 :: l=6 mid=6 r=6 :: **Last 8:** `a[mid]` = 10 > 8: go left. :: dim=0,1,2,3,4,5
5 7 7 8 8 8 10 :: l=6 r=5 :: **Last 8:** l > r, stop. Answer 5. :: g=5 dim=0,1,2,3,4,6
```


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

<!-- how-it-works -->
**How it works, step by step**

`a = {4, 5, 6, 7, 0, 1, 2}`:

Shaded = the sorted half. Faded = already thrown away.

```steps
4 5 6 7 0 1 2 :: l=0 mid=3 r=6 :: **Target 0:** left half 4..7 is sorted. 0 is not in it → search right. :: win=0..3
4 5 6 7 0 1 2 :: l=4 mid=5 r=6 :: **Target 0:** left half 0..1 is sorted. 0 is in it → search left. :: win=4..5 dim=0,1,2,3
4 5 6 7 0 1 2 :: l=4 mid=4 r=4 :: **Target 0:** `a[mid]` = 0, found at 4. :: g=4 dim=0,1,2,3,5,6
4 5 6 7 0 1 2 :: l=0 mid=3 r=6 :: **Target 3:** left half 4..7 is sorted. 3 is not in it → search right. :: win=0..3
4 5 6 7 0 1 2 :: l=4 mid=5 r=6 :: **Target 3:** left half 0..1 is sorted. 3 is not in it → search right. :: win=4..5 dim=0,1,2,3
4 5 6 7 0 1 2 :: l=6 mid=6 r=6 :: **Target 3:** left half 2..2 is sorted. 3 is not in it → search right. :: win=6..6 dim=0,1,2,3,4,5
4 5 6 7 0 1 2 :: l=7 r=6 :: **Target 3:** l > r: not found, −1. :: dim=0..6
```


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

<!-- how-it-works -->
**How it works, step by step**

Binary search over the speeds, not over the piles `{3, 6, 7, 11}`:

The boxes are speeds 1 to 11. Green = finishes in 8 hours, red = too slow.

```steps
1 2 3 4 5 6 7 8 9 10 11 :: l=0 mid=5 r=10 :: Speed 6: 1 + 1 + 2 + 2 = 6 hours → works, try slower: r = mid :: g=5 noindex
1 2 3 4 5 6 7 8 9 10 11 :: l=0 mid=2 r=5 :: Speed 3: 1 + 2 + 3 + 4 = 10 hours → too slow: l = mid + 1 :: r=2 dim=6,7,8,9,10 noindex
1 2 3 4 5 6 7 8 9 10 11 :: l=3 mid=4 r=5 :: Speed 5: 1 + 2 + 2 + 3 = 8 hours → works, try slower: r = mid :: g=4 dim=0,1,2,6,7,8,9,10 noindex
1 2 3 4 5 6 7 8 9 10 11 :: l=3 mid=3 r=4 :: Speed 4: 1 + 2 + 2 + 3 = 8 hours → works, try slower: r = mid :: g=3 dim=0,1,2,5,6,7,8,9,10 noindex
1 2 3 4 5 6 7 8 9 10 11 :: l=r=3 :: l = r = **4**: the smallest speed that works. :: g=3 dim=0,1,2,4,5,6,7,8,9,10 noindex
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

<!-- how-it-works -->
**How it works, step by step**

n = 27: find the biggest `mid` with `mid × mid ≤ 27`:

| Range l..r | mid | mid² | Action | Answer so far |
|---|---|---|---|---|
| 0..27 | 13 | 169 | > 27: go left | 0 |
| 0..12 | 6 | 36 | > 27: go left | 0 |
| 0..5 | 2 | 4 | ≤ 27: save, go right | 2 |
| 3..5 | 4 | 16 | ≤ 27: save, go right | 4 |
| 5..5 | 5 | 25 | ≤ 27: save, go right | 5 |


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

<!-- practice-link -->
**Next:** [Binary Search: practice questions](06_binary_search_practice.md), 15 LeetCode problems by level (Infosys/Accenture, Zoho, Google/Amazon).
