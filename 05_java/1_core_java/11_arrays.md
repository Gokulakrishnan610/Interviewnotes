# 11 – Arrays

An **array** stores many values of the **same type**, side by side in memory. Its size is **fixed**.

```
index:    0    1    2    3    4
        ┌────┬────┬────┬────┬────┐
 arr →  │ 10 │ 20 │ 30 │ 40 │ 50 │      length = 5, last index = length - 1 = 4
        └────┴────┴────┴────┴────┘
```

## 1. Create and use

```java
import java.util.Arrays;

public class ArrayBasics {
    public static void main(String[] args) {
        int[] a = new int[3];               // 0 0 0 (default values)
        int[] b = {10, 20, 30, 40, 50};
        a[0] = 7;
        System.out.println(a[0] + " " + a[1] + " " + b.length);

        for (int i = 0; i < b.length; i++) System.out.print(b[i] + " ");
        System.out.println();
        System.out.println(Arrays.toString(b));   // prints the whole array

        int[] same = b;                     // NOT a copy: both names point to one array
        int[] copy = b.clone();             // a real copy
        b[0] = 99;
        System.out.println(same[0] + " " + copy[0]);
    }
}
```

Output:

```text
7 0 5
10 20 30 40 50
[10, 20, 30, 40, 50]
99 10
```

- `b[5]` throws `ArrayIndexOutOfBoundsException`.
- Printing `b` directly shows something like `[I@1b6d3586`. Use `Arrays.toString(b)`.
- Compare contents with `Arrays.equals(a, b)`. `==` compares addresses.

## 2. Cost of operations

| Operation | Time | Why |
|---|---|---|
| Read or write `a[i]` | O(1) | The address is calculated directly |
| Search (unsorted) | O(n) | May check everything |
| Insert or delete in the middle | O(n) | The other elements must move |

## 3. Max, min, sum and average

```java
public class MaxMinSum {
    public static void main(String[] args) {
        int[] a = {12, 45, 7, 89, 23};
        int max = a[0], min = a[0], sum = 0;    // start with a[0], not 0: values may be negative
        for (int x : a) {
            if (x > max) max = x;
            if (x < min) min = x;
            sum += x;
        }
        System.out.println(max + " " + min + " " + sum + " " + (double) sum / a.length);
    }
}
```

Output:

```text
89 7 176 35.2
```

## 4. Reverse in place
Swap the two ends and move inwards.

```
[1 2 3 4 5] → swap 1,5 → [5 2 3 4 1] → swap 2,4 → [5 4 3 2 1]
```

```java
import java.util.Arrays;

public class ReverseArray {
    public static void main(String[] args) {
        int[] a = {1, 2, 3, 4, 5};
        int left = 0, right = a.length - 1;
        while (left < right) {
            int t = a[left];
            a[left] = a[right];
            a[right] = t;
            left++;
            right--;
        }
        System.out.println(Arrays.toString(a));
    }
}
```

Output:

```text
[5, 4, 3, 2, 1]
```

## Solved problem: second largest element

**Idea:** keep two variables. When a new largest comes, the old largest becomes the second largest.

```java
public class SecondLargest {
    public static void main(String[] args) {
        int[] a = {10, 45, 45, 32, 7};
        int first = Integer.MIN_VALUE, second = Integer.MIN_VALUE;
        for (int x : a) {
            if (x > first) {
                second = first;
                first = x;
            } else if (x > second && x != first) {    // x != first skips duplicates of the largest
                second = x;
            }
        }
        System.out.println(second);
    }
}
```

Output:

```text
32
```

## Try yourself
1. Count the even and odd numbers in an array.
2. Check whether an array is sorted. *(Compare `a[i]` with `a[i + 1]`, up to `length - 1`.)*
3. Insert a value at a given position in an array. *(Create an array one size bigger.)*

**Full reference:** Every `Arrays` method with examples: [Arrays methods reference](../5_java_methods_reference/01_arrays.md).
