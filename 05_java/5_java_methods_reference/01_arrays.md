# 01 – Arrays: Every Method

An **array** is a fixed-size block of elements of one type. It has no methods of its own except `length` (a field) and `clone()`; almost all the useful methods are **static methods in `java.util.Arrays`**, plus `System.arraycopy`.

Every result in the tables below came from actually running the example on Java 23.

## 1. Creating arrays and the built-in parts

```java
int[] a = new int[5];                 // [0, 0, 0, 0, 0]  default values
int[] b = {5, 2, 8, 1};               // literal
String[] names = new String[3];       // [null, null, null]
int[][] grid = new int[3][4];         // 3 rows, 4 columns
int[][] jagged = {{1}, {2, 3}, {4, 5, 6}};   // rows of different lengths
```

| Default value | Types |
|---|---|
| `0` | `byte, short, int, long` |
| `0.0` | `float, double` |
| `'\u0000'` | `char` |
| `false` | `boolean` |
| `null` | any object (`String`, `Integer`, ...) |

Each row below starts from this setup:

```java
int[] a = {5, 2, 8, 1};
int[][] grid = {{1, 2, 3}, {4, 5, 6}};
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `array.length` | Number of elements (a field, not a method: no brackets) | `a.length` | `4` |
| `array[i]` | Read the element at index i (0-based) | `a[2]` | `8` |
| `array[i] = v` | Change the element at index i | `a[0] = 9;` | `a = [9, 2, 8, 1]` |
| `array[i]` | Index outside 0..length-1 throws | `a[4]` | `throws ArrayIndexOutOfBoundsException` |
| `array.clone()` | New array with the same elements (shallow copy) | `a.clone()` | `[5, 2, 8, 1]` |
| `grid[r][c]` | 2D: row r, column c | `grid[1][2]` | `6` |
| `grid.length / grid[0].length` | Rows / columns of a 2D array | `grid.length + " rows, " + grid[0].length + " cols"` | `"2 rows, 3 cols"` |

## 2. Printing

Each row below starts from this setup:

```java
int[] a = {5, 2, 8, 1};
int[][] grid = {{1, 2}, {3, 4}};
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `String Arrays.toString(int[] a)` | Readable text of a 1D array (works for every type) | `Arrays.toString(a)` | `"[5, 2, 8, 1]"` |
| `System.out.println(a)` | Printing the array directly shows its type and hash, not the values | `String.valueOf(a).startsWith("[I@")` | `true` |
| `String Arrays.deepToString(Object[] a)` | Readable text of 2D / nested arrays | `Arrays.deepToString(grid)` | `"[[1, 2], [3, 4]]"` |
| `Arrays.toString(grid)` | toString on a 2D array prints the inner arrays' addresses | `Arrays.toString(grid).startsWith("[[I@")` | `true` |

## 3. Sorting

Each row below starts from this setup:

```java
int[] a = {5, 2, 8, 1, 9, 3};
String[] s = {"banana", "Apple", "cherry"};
Integer[] boxed = {5, 2, 8, 1};
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `void Arrays.sort(int[] a)` | Sort ascending, in place (dual-pivot quicksort for primitives) | `Arrays.sort(a);` | `a = [1, 2, 3, 5, 8, 9]` |
| `void Arrays.sort(int[] a, int from, int to)` | Sort only indexes from..to-1 | `int[] b = {9, 7, 5, 3, 1}; Arrays.sort(b, 1, 4);` | `b = [9, 3, 5, 7, 1]` |
| `void Arrays.sort(T[] a)` | Objects: natural order (Comparable); uppercase comes before lowercase | `Arrays.sort(s);` | `s = [Apple, banana, cherry]` |
| `void Arrays.sort(T[] a, Comparator c)` | Objects with your own order | `Arrays.sort(s, String.CASE_INSENSITIVE_ORDER);` | `s = [Apple, banana, cherry]` |
| `Arrays.sort(T[], Collections.reverseOrder())` | Descending: only for object arrays (Integer[], not int[]) | `Arrays.sort(boxed, Collections.reverseOrder());` | `boxed = [8, 5, 2, 1]` |
| `Arrays.sort(T[], Comparator)` | Sort by a key, e.g. length | `String[] w = {"ccc", "a", "bb"}; Arrays.sort(w, Comparator.comparingInt(String::length));` | `w = [a, bb, ccc]` |
| `void Arrays.sort(T[] a, int from, int to, Comparator c)` | Part of an object array with a comparator | `Integer[] c = {1, 5, 3, 9, 7}; Arrays.sort(c, 1, 4, Collections.reverseOrder());` | `c = [1, 9, 5, 3, 7]` |
| `void Arrays.parallelSort(int[] a)` | Same result as sort, uses many threads (worth it for big arrays) | `int[] p = {4, 3, 2, 1}; Arrays.parallelSort(p);` | `p = [1, 2, 3, 4]` |
| `sort int[] descending` | Trick for primitives: sort, then reverse (or use boxed + reverseOrder) | `int[] d = {3, 1, 2}; Arrays.sort(d); for (int i = 0, j = d.length - 1; i < j; i++, j--) { int t = d[i]; d[i] = d[j]; d[j] = t; }` | `d = [3, 2, 1]` |
| `sort 2D by first column` | Sort rows of an int[][] (intervals) by a column | `int[][] iv = {{3, 4}, {1, 2}, {2, 9}}; Arrays.sort(iv, (x, y) -> x[0] - y[0]);` | `iv = [[1, 2], [2, 9], [3, 4]]` |

## 4. Searching and comparing

Each row below starts from this setup:

```java
int[] sorted = {1, 3, 5, 7, 9};
int[] x = {1, 2, 3};
int[] y = {1, 2, 3};
int[] z = {1, 2, 4};
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `int Arrays.binarySearch(int[] a, int key)` | Index of key in a SORTED array, O(log n) | `Arrays.binarySearch(sorted, 7)` | `3` |
| `Arrays.binarySearch (not found)` | Not found: returns -(insertion point) - 1 | `Arrays.binarySearch(sorted, 4)` | `-3` |
| `int Arrays.binarySearch(int[] a, int from, int to, int key)` | Search only indexes from..to-1 | `Arrays.binarySearch(sorted, 0, 3, 5)` | `2` |
| `int Arrays.binarySearch(T[] a, T key, Comparator c)` | Object arrays sorted with that comparator | `Arrays.binarySearch(new String[] {"c", "b", "a"}, "b", Collections.reverseOrder())` | `1` |
| `boolean Arrays.equals(int[] a, int[] b)` | Same length and same elements in order | `Arrays.equals(x, y)` | `true` |
| `a == b` | == compares references, not contents | `x == y` | `false` |
| `a.equals(b)` | Arrays don't override equals: same as == | `x.equals(y)` | `false` |
| `boolean Arrays.equals(a, from, to, b, from, to)` | Compare ranges of two arrays | `Arrays.equals(x, 0, 2, z, 0, 2)` | `true` |
| `boolean Arrays.deepEquals(Object[] a, Object[] b)` | Compare 2D / nested arrays by content | `Arrays.deepEquals(new int[][] {{1, 2}}, new int[][] {{1, 2}})` | `true` |
| `int Arrays.compare(int[] a, int[] b)` | Dictionary-order compare: negative, 0 or positive | `Arrays.compare(x, z)` | `-1` |
| `int Arrays.compareUnsigned(byte[] a, byte[] b)` | Same, but treats numbers as unsigned (-1 becomes 255) | `Arrays.compareUnsigned(new byte[] {-1}, new byte[] {1})` | `254` |
| `int Arrays.mismatch(int[] a, int[] b)` | First index where they differ, -1 if equal | `Arrays.mismatch(x, z)` | `2` |
| `int Arrays.hashCode(int[] a)` | Hash code based on contents (equal arrays → equal hash) | `Arrays.hashCode(x) == Arrays.hashCode(y)` | `true` |
| `int Arrays.deepHashCode(Object[] a)` | Content hash for nested arrays | `Arrays.deepHashCode(new int[][] {{1}}) == Arrays.deepHashCode(new int[][] {{1}})` | `true` |

## 5. Filling, copying, resizing

Each row below starts from this setup:

```java
int[] a = {1, 2, 3, 4, 5};
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `void Arrays.fill(int[] a, int val)` | Set every element to val | `int[] f = new int[4]; Arrays.fill(f, 7);` | `f = [7, 7, 7, 7]` |
| `void Arrays.fill(int[] a, int from, int to, int val)` | Fill a range | `int[] f = new int[5]; Arrays.fill(f, 1, 3, 9);` | `f = [0, 9, 9, 0, 0]` |
| `fill a 2D array` | fill works on one row at a time | `int[][] g = new int[2][3]; for (int[] row : g) Arrays.fill(row, -1);` | `g = [[-1, -1, -1], [-1, -1, -1]]` |
| `int[] Arrays.copyOf(int[] a, int newLength)` | New array; cuts or pads with defaults | `Arrays.copyOf(a, 3)` | `[1, 2, 3]` |
| `Arrays.copyOf (longer)` | Grow an array (padding with 0) | `Arrays.copyOf(a, 7)` | `[1, 2, 3, 4, 5, 0, 0]` |
| `int[] Arrays.copyOfRange(int[] a, int from, int to)` | New array of indexes from..to-1 | `Arrays.copyOfRange(a, 1, 4)` | `[2, 3, 4]` |
| `void System.arraycopy(src, srcPos, dest, destPos, length)` | Fast copy into an existing array | `int[] d = new int[6]; System.arraycopy(a, 0, d, 1, 5);` | `d = [0, 1, 2, 3, 4, 5]` |
| `void Arrays.setAll(int[] a, IntUnaryOperator f)` | Set a[i] = f(i) | `int[] sq = new int[5]; Arrays.setAll(sq, i -> i * i);` | `sq = [0, 1, 4, 9, 16]` |
| `void Arrays.parallelSetAll(int[] a, IntUnaryOperator f)` | Same, in parallel | `int[] t = new int[4]; Arrays.parallelSetAll(t, i -> i * 10);` | `t = [0, 10, 20, 30]` |
| `void Arrays.parallelPrefix(int[] a, IntBinaryOperator op)` | Running result in place (prefix sum) | `int[] p = {1, 2, 3, 4}; Arrays.parallelPrefix(p, Integer::sum);` | `p = [1, 3, 6, 10]` |

## 6. Converting

Each row below starts from this setup:

```java
int[] a = {3, 1, 2};
String[] s = {"x", "y", "z"};
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `List<T> Arrays.asList(T... a)` | Fixed-size List backed by the array | `Arrays.asList(s)` | `[x, y, z]` |
| `asList().add()` | Size can't change | `Arrays.asList(s).add("w")` | `throws UnsupportedOperationException` |
| `asList().set()` | set works and changes the array too | `List<String> l = Arrays.asList(s); l.set(0, "Q");` | `s = [Q, y, z]` |
| `Arrays.asList(int[]) trap` | With a primitive array you get a List with ONE element (the array) | `Arrays.asList(a).size()` | `1` |
| `IntStream Arrays.stream(int[] a)` | Stream over the array (sum, max, filter, ...) | `Arrays.stream(a).sum()` | `6` |
| `Arrays.stream(a).max()` | Largest element | `Arrays.stream(a).max().getAsInt()` | `3` |
| `Arrays.stream(a, from, to)` | Stream over a range | `Arrays.stream(a, 0, 2).sum()` | `4` |
| `int[] → List<Integer>` | Box the primitives | `Arrays.stream(a).boxed().toList()` | `[3, 1, 2]` |
| `List<Integer> → int[]` | Unbox back | `List.of(4, 5, 6).stream().mapToInt(Integer::intValue).toArray()` | `[4, 5, 6]` |
| `String[] → List<String> (modifiable)` | Wrap in a new ArrayList | `new ArrayList<>(Arrays.asList(s)).getClass().getSimpleName()` | `"ArrayList"` |
| `List → String[]` | toArray with an array type | `List.of("p", "q").toArray(new String[0])` | `[p, q]` |
| `char[] → String` | new String(chars) or String.valueOf(chars) | `new String(new char[] {'h', 'i'})` | `"hi"` |
| `String → char[]` | toCharArray | `"hey".toCharArray()` | `[h, e, y]` |
| `Spliterator Arrays.spliterator(int[] a)` | Splittable iterator used by parallel streams | `Arrays.spliterator(a).estimateSize()` | `3L` |

## 7. Common array patterns (complete program)

```java
import java.util.Arrays;

public class ArrayPatterns {
    public static void main(String[] args) {
        int[] nums = {4, 9, 2, 9, 7};

        // max, min, sum without streams
        int max = Integer.MIN_VALUE, min = Integer.MAX_VALUE, sum = 0;
        for (int n : nums) { max = Math.max(max, n); min = Math.min(min, n); sum += n; }
        System.out.println("max=" + max + " min=" + min + " sum=" + sum);

        // reverse in place
        int[] r = nums.clone();
        for (int i = 0, j = r.length - 1; i < j; i++, j--) { int t = r[i]; r[i] = r[j]; r[j] = t; }
        System.out.println("reversed " + Arrays.toString(r));

        // rotate right by 1
        int[] rot = new int[nums.length];
        for (int i = 0; i < nums.length; i++) rot[(i + 1) % nums.length] = nums[i];
        System.out.println("rotated  " + Arrays.toString(rot));

        // prefix sums
        int[] pre = new int[nums.length + 1];
        for (int i = 0; i < nums.length; i++) pre[i + 1] = pre[i] + nums[i];
        System.out.println("prefix   " + Arrays.toString(pre));

        // frequency of values 0..9
        int[] freq = new int[10];
        for (int n : nums) freq[n]++;
        System.out.println("count of 9 = " + freq[9]);

        // 2D: transpose
        int[][] m = {{1, 2, 3}, {4, 5, 6}};
        int[][] t = new int[3][2];
        for (int i = 0; i < 2; i++) for (int j = 0; j < 3; j++) t[j][i] = m[i][j];
        System.out.println("transpose " + Arrays.deepToString(t));
    }
}
```

Output:

```text
max=9 min=2 sum=31
reversed [7, 9, 2, 9, 4]
rotated  [7, 4, 9, 2, 9]
prefix   [0, 4, 13, 15, 24, 31]
count of 9 = 2
transpose [[1, 4], [2, 5], [3, 6]]
```

## 8. Interview points
- **Array vs ArrayList:** fixed size and holds primitives vs grows automatically and holds only objects.
- **Time:** access by index O(1); search O(n) (O(log n) with `binarySearch` on a sorted array); insert/delete in the middle O(n) because elements shift.
- **`Arrays.sort` algorithm:** dual-pivot quicksort for primitives (not stable, but equal primitives can't be told apart); TimSort for objects (stable, O(n log n)).
- **`Arrays.asList` traps:** fixed size (`add` throws), and with `int[]` you get a list of one `int[]`.
- **Copying:** `clone()`, `Arrays.copyOf`, `System.arraycopy` are all **shallow**: for a 2D array, the rows are shared. Deep copy a 2D array row by row.
- **Arrays are covariant:** `Object[] o = new String[2]; o[0] = 1;` compiles but throws `ArrayStoreException` at run time.
