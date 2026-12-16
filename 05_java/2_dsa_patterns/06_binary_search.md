# 06 – Binary Search Patterns

Basic binary search is in Core Java file 17. Here are its other uses.

**Use it when:** the data is sorted, **or** the answer follows a "no no no yes yes yes" order.

## Problem 1: first and last position
When you find the target, **save it and keep searching** on one side.

<!-- how-it-works -->
**How it works, step by step**

`a = {5, 7, 7, 8, 8, 8, 10}`, target 8. Two searches: one keeps going left after a hit, the other keeps going right:

| Search | mid | a[mid] | Action | Saved answer |
|---|---|---|---|---|
| first | 3 | 8 | found: save, go LEFT | 3 |
| first | 1 | 7 | too small: l = mid + 1 | 3 |
| first | 2 | 7 | too small: l = mid + 1 | 3 |
| last | 3 | 8 | found: save, go RIGHT | 3 |
| last | 5 | 8 | found: save, go RIGHT | 5 |
| last | 6 | 10 | too big: r = mid − 1 | 5 |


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

```mermaid
flowchart TD
    M{"a[mid] is the target?"} -- yes --> F[return mid]:::ok
    M -- no --> S{"is the left half sorted? a[l] ≤ a[mid]"}
    S -- yes --> L{"target between a[l] and a[mid]?"}
    L -- yes --> L1["r = mid − 1 : search left"]
    L -- no --> L2["l = mid + 1 : search right"]
    S -- "no, so the right half is sorted" --> R{"target between a[mid] and a[r]?"}
    R -- yes --> R1["l = mid + 1 : search right"]
    R -- no --> R2["r = mid − 1 : search left"]
classDef ok fill:#2e7d32,color:#fff,stroke:#1b5e20
```

`a = {4, 5, 6, 7, 0, 1, 2}`:

| Target | Range l..r | mid (value) | Sorted half | Action |
|---|---|---|---|---|
| 0 | 0..6 | 3 (7) | left `[4, 5, 6, 7]` | 0 is not inside: l = mid + 1 |
| 0 | 4..6 | 5 (1) | left `[0, 1]` | 0 is inside: r = mid − 1 |
| 0 | 4..4 | 4 (0) | – | a[mid] == target: return 4 |
| 3 | 0..6 | 3 (7) | left `[4, 5, 6, 7]` | 3 is not inside: l = mid + 1 |
| 3 | 4..6 | 5 (1) | left `[0, 1]` | 3 is not inside: l = mid + 1 |
| 3 | 6..6 | 6 (2) | left `[2]` | 3 is not inside: l = mid + 1 |
| 3 | 7..6 |  |  | l > r: return −1 |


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

```mermaid
flowchart LR
    s1["speed 1 : 27 h"]:::bad --> s2["speed 2 : 15 h"]:::bad --> s3["speed 3 : 10 h"]:::bad --> s4["speed 4 : 8 h"]:::ok --> s5["speed 5 : 8 h"]:::ok --> s6["speed 6 : 6 h"]:::ok
classDef ok fill:#2e7d32,color:#fff,stroke:#1b5e20
classDef bad fill:#b71c1c,color:#fff,stroke:#7f0000
```

Red speeds are too slow for 8 hours, green ones work. Binary search finds the first green one without trying them all:

| Range l..r | Speed mid | Hours for piles 3, 6, 7, 11 | ≤ 8? | Action |
|---|---|---|---|---|
| 1..11 | 6 | 1 + 1 + 2 + 2 = 6 | yes | r = mid |
| 1..6 | 3 | 1 + 2 + 3 + 4 = 10 | no | l = mid + 1 |
| 4..6 | 5 | 1 + 2 + 2 + 3 = 8 | yes | r = mid |
| 4..5 | 4 | 1 + 2 + 2 + 3 = 8 | yes | r = mid |
| 4..4 |  |  |  | l == r: answer 4 |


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
