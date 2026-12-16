# 17 – Searching, Sorting and Big-O

## 1. Big-O: how the work grows

| Big-O | Name | Steps for n = 1,000 | Example |
|---|---|---|---|
| O(1) | Constant | 1 | `a[i]` |
| O(log n) | Logarithmic | about 10 | Binary search |
| O(n) | Linear | 1,000 | One loop |
| O(n log n) | | about 10,000 | Merge sort |
| O(n²) | Quadratic | 1,000,000 | Two nested loops |
| O(2ⁿ) | Exponential | Impossible | All subsets |

Count the nested loops, keep the biggest term and drop constants: `3n² + 5n` → O(n²).

## 2. Linear vs binary search
**Binary search** works only on a **sorted** array. Check the middle and throw away half.

```
find 23 in [2 5 8 12 16 23 38]
   l=0 r=6 mid=3 → 12 < 23 → go right
   l=4 r=6 mid=5 → 23 found at index 5
```

```java
public class BinarySearch {
    static int search(int[] a, int target) {
        int l = 0, r = a.length - 1;
        while (l <= r) {
            int mid = l + (r - l) / 2;        // same as (l + r) / 2, but cannot overflow
            if (a[mid] == target) return mid;
            if (a[mid] < target) l = mid + 1;
            else r = mid - 1;
        }
        return -1;
    }

    public static void main(String[] args) {
        int[] a = {2, 5, 8, 12, 16, 23, 38};
        System.out.println(search(a, 23) + " " + search(a, 7));
    }
}
```

Output:

```text
5 -1
```

## 3. The three simple sorts

| Sort | Idea |
|---|---|
| **Bubble** | Compare neighbours and swap. The biggest goes to the end in each round |
| **Selection** | Find the smallest in the rest and put it at the front |
| **Insertion** | Pick the next element and insert it in its place on the left, like sorting cards |

```java
import java.util.Arrays;

public class SimpleSorts {
    static void bubble(int[] a) {
        for (int i = 0; i < a.length - 1; i++) {
            boolean swapped = false;
            for (int j = 0; j < a.length - 1 - i; j++) {    // the last i elements are already sorted
                if (a[j] > a[j + 1]) {
                    int t = a[j]; a[j] = a[j + 1]; a[j + 1] = t;
                    swapped = true;
                }
            }
            if (!swapped) return;         // no swaps: already sorted
        }
    }

    static void selection(int[] a) {
        for (int i = 0; i < a.length - 1; i++) {
            int min = i;
            for (int j = i + 1; j < a.length; j++) {
                if (a[j] < a[min]) min = j;
            }
            int t = a[i]; a[i] = a[min]; a[min] = t;
        }
    }

    static void insertion(int[] a) {
        for (int i = 1; i < a.length; i++) {
            int key = a[i], j = i - 1;
            while (j >= 0 && a[j] > key) {
                a[j + 1] = a[j];          // move bigger ones to the right
                j--;
            }
            a[j + 1] = key;
        }
    }

    public static void main(String[] args) {
        int[] a = {5, 2, 9, 1}, b = {5, 2, 9, 1}, c = {5, 2, 9, 1};
        bubble(a);
        selection(b);
        insertion(c);
        System.out.println(Arrays.toString(a) + Arrays.toString(b) + Arrays.toString(c));
    }
}
```

Output:

```text
[1, 2, 5, 9][1, 2, 5, 9][1, 2, 5, 9]
```

## 4. Merge sort and quick sort

**Merge sort:** split in half, sort both halves, merge them.
**Quick sort:** pick a pivot, put smaller ones on its left and bigger ones on its right, repeat on both sides.

```java
import java.util.Arrays;

public class FastSorts {
    static void mergeSort(int[] a, int l, int r) {
        if (l >= r) return;
        int mid = (l + r) / 2;
        mergeSort(a, l, mid);
        mergeSort(a, mid + 1, r);
        int[] t = new int[r - l + 1];
        int i = l, j = mid + 1, k = 0;
        while (i <= mid && j <= r) t[k++] = a[i] <= a[j] ? a[i++] : a[j++];
        while (i <= mid) t[k++] = a[i++];
        while (j <= r) t[k++] = a[j++];
        for (k = 0; k < t.length; k++) a[l + k] = t[k];
    }

    static void quickSort(int[] a, int l, int r) {
        if (l >= r) return;
        int pivot = a[r], p = l;            // p = where the next smaller element goes
        for (int i = l; i < r; i++) {
            if (a[i] < pivot) {
                int t = a[i]; a[i] = a[p]; a[p] = t;
                p++;
            }
        }
        a[r] = a[p];
        a[p] = pivot;                       // the pivot is now in its final place
        quickSort(a, l, p - 1);
        quickSort(a, p + 1, r);
    }

    public static void main(String[] args) {
        int[] a = {38, 27, 43, 3, 9}, b = {38, 27, 43, 3, 9};
        mergeSort(a, 0, a.length - 1);
        quickSort(b, 0, b.length - 1);
        System.out.println(Arrays.toString(a) + Arrays.toString(b));
    }
}
```

Output:

```text
[3, 9, 27, 38, 43][3, 9, 27, 38, 43]
```

| Sort | Best | Average | Worst | Extra space | Stable? |
|---|---|---|---|---|---|
| Bubble | O(n) | O(n²) | O(n²) | O(1) | Yes |
| Selection | O(n²) | O(n²) | O(n²) | O(1) | No |
| Insertion | O(n) | O(n²) | O(n²) | O(1) | Yes |
| Merge | O(n log n) | O(n log n) | O(n log n) | O(n) | Yes |
| Quick | O(n log n) | O(n log n) | O(n²) | O(log n) average | No |

**Stable** = equal elements keep their original order. In real code, use `Arrays.sort(a)`.

## Solved problem: sort even positions ascending and odd positions descending
Positions here are indexes. Split the array, sort both parts, then put them back.

```java
import java.util.Arrays;

public class EvenOddSort {
    public static void main(String[] args) {
        int[] a = {5, 2, 1, 8, 3, 4};
        int n = a.length;
        int[] even = new int[(n + 1) / 2], odd = new int[n / 2];
        for (int i = 0; i < n; i++) {
            if (i % 2 == 0) even[i / 2] = a[i];
            else odd[i / 2] = a[i];
        }
        Arrays.sort(even);
        Arrays.sort(odd);
        for (int i = 0; i < n; i++) {
            if (i % 2 == 0) a[i] = even[i / 2];
            else a[i] = odd[odd.length - 1 - i / 2];    // read from the end = descending
        }
        System.out.println(Arrays.toString(a));
    }
}
```

Output:

```text
[1, 8, 3, 4, 5, 2]
```

## Try yourself
1. Find the first position of 5 in `{1, 5, 5, 5, 9}` using binary search. *(Answer: 1. When found, save it and keep going left.)*
2. Sort the characters of a String without `Arrays.sort`.
3. Find the 3rd largest number in an array.
