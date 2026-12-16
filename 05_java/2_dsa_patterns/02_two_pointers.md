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

```mermaid
flowchart LR
    S["sum = a[L] + a[R]"] --> C{compare with target}
    C -- equal --> F["found: L++ and R--"]
    C -- smaller --> L["L++ to get a bigger number"]
    C -- bigger --> R["R-- to get a smaller number"]
```

With `a = {1, 3, 4, 6, 8, 11}` and target 10 (L and R are shown next to the value they point at):

| Pointers (L, R) | Sum (target 10) | Action |
|---|---|---|
| `1(L) 3 4 6 8 11(R)` | 1 + 11 = 12 | too big: R moves left |
| `1(L) 3 4 6 8(R) 11` | 1 + 8 = 9 | too small: L moves right |
| `1 3(L) 4 6 8(R) 11` | 3 + 8 = 11 | too big: R moves left |
| `1 3(L) 4 6(R) 8 11` | 3 + 6 = 9 | too small: L moves right |
| `1 3 4(L) 6(R) 8 11` | 4 + 6 = 10 | equal: print it, move both |
| `1 3 4(R) 6(L) 8 11` |  | L has passed R: stop |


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

`a = {1, 1, 2, 2, 2, 3}`. Everything up to `slow` is the unique part.

| fast | a[fast] | Action | Array (S = slow, F = fast) |
|---|---|---|---|
| 1 | 1 | same as a[slow]: skip | `1(S) 1(F) 2 2 2 3` |
| 2 | 2 | new value: slow → 1, copy 2 | `1 2(S) 2(F) 2 2 3` |
| 3 | 2 | same as a[slow]: skip | `1 2(S) 2 2(F) 2 3` |
| 4 | 2 | same as a[slow]: skip | `1 2(S) 2 2 2(F) 3` |
| 5 | 3 | new value: slow → 2, copy 3 | `1 2 3(S) 2 2 3(F)` |

The answer is the first `slow + 1` elements: `1 2 3`.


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

```mermaid
flowchart LR
    W["width = R − L"] --> A["area = width × shorter wall"]
    A --> M{which wall is shorter?}
    M -- "left" --> L["L++ : the short wall can't do better"]
    M -- "right or equal" --> R["R--"]
```

`h = {1, 8, 6, 2, 5, 4, 8, 3, 7}`:

| L (height) | R (height) | Width × shorter = area | Best | Move |
|---|---|---|---|---|
| 0 (1) | 8 (7) | 8 × 1 = 8 | 8 | L moves (shorter) |
| 1 (8) | 8 (7) | 7 × 7 = 49 | 49 | R moves (shorter or equal) |
| 1 (8) | 7 (3) | 6 × 3 = 18 | 49 | R moves (shorter or equal) |
| 1 (8) | 6 (8) | 5 × 8 = 40 | 49 | R moves (shorter or equal) |
| 1 (8) | 5 (4) | 4 × 4 = 16 | 49 | R moves (shorter or equal) |
| 1 (8) | 4 (5) | 3 × 5 = 15 | 49 | R moves (shorter or equal) |
| 1 (8) | 3 (2) | 2 × 2 = 4 | 49 | R moves (shorter or equal) |
| 1 (8) | 2 (6) | 1 × 6 = 6 | 49 | R moves (shorter or equal) |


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

After sorting: `[-4, -1, -1, 0, 1, 2]`. Fix `i`, then two pointers on the rest looking for sum 0:

| First number | Pointers | Sum | Action |
|---|---|---|---|
| i=0 (-4) | `-4(i) -1(L) -1 0 1 2(R)` | -3 | too small: L++ |
| i=0 (-4) | `-4(i) -1 -1(L) 0 1 2(R)` | -3 | too small: L++ |
| i=0 (-4) | `-4(i) -1 -1 0(L) 1 2(R)` | -2 | too small: L++ |
| i=0 (-4) | `-4(i) -1 -1 0 1(L) 2(R)` | -1 | too small: L++ |
| i=1 (-1) | `-4 -1(i) -1(L) 0 1 2(R)` | 0 | found -1 -1 2; skip repeats, move both |
| i=1 (-1) | `-4 -1(i) -1 0(L) 1(R) 2` | 0 | found -1 0 1; skip repeats, move both |
| i=2 (-1) |  |  | same as previous first number: skip |
| i=3 (0) | `-4 -1 -1 0(i) 1(L) 2(R)` | 3 | too big: R-- |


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

```mermaid
flowchart LR
    Z["0 .. lo−1 : all 0s"]:::ok --- O["lo .. mid−1 : all 1s"]:::a --- U["mid .. hi : not checked yet"] --- W["hi+1 .. end : all 2s"]:::b
classDef ok fill:#2e7d32,color:#fff,stroke:#1b5e20
classDef a fill:#1565c0,color:#fff,stroke:#0d47a1
classDef b fill:#ef6c00,color:#fff,stroke:#e65100
```

The array is always split into these four parts. Each step shrinks the unchecked part by one.

| Before (lo, mid, hi) | a[mid] | Action | After |
|---|---|---|---|
| `2(lo/mid) 0 2 1 1 0(hi)` | 2 | 2: swap with hi, hi-- (mid stays) | `[0, 0, 2, 1, 1, 2]` |
| `0(lo/mid) 0 2 1 1(hi) 2` | 0 | 0: swap with lo, lo++ and mid++ | `[0, 0, 2, 1, 1, 2]` |
| `0 0(lo/mid) 2 1 1(hi) 2` | 0 | 0: swap with lo, lo++ and mid++ | `[0, 0, 2, 1, 1, 2]` |
| `0 0 2(lo/mid) 1 1(hi) 2` | 2 | 2: swap with hi, hi-- (mid stays) | `[0, 0, 1, 1, 2, 2]` |
| `0 0 1(lo/mid) 1(hi) 2 2` | 1 | 1: already in the middle, mid++ | `[0, 0, 1, 1, 2, 2]` |
| `0 0 1(lo) 1(mid/hi) 2 2` | 1 | 1: already in the middle, mid++ | `[0, 0, 1, 1, 2, 2]` |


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
