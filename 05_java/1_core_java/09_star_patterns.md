# 09 – Star and Number Patterns

These are for **nested loop practice**. They are different from the *DSA patterns* (two pointers, sliding window) in part 2.

## The 3-step method for every pattern
1. **Outer loop = rows.** Count the lines.
2. **Inner loops = what is in one row**, from left to right: first spaces, then stars.
3. **Make a table** of row number vs spaces and stars, and find the formula.

Example for a pyramid with `n = 4`:

| Row i | Spaces | Stars |
|---|---|---|
| 1 | 3 | 1 |
| 2 | 2 | 3 |
| 3 | 1 | 5 |
| 4 | 0 | 7 |
| **Formula** | `n - i` | `2*i - 1` |

Once you have the formula, the code writes itself.

## 1. Square, right triangle and inverted triangle

```java
public class Basic3 {
    public static void main(String[] args) {
        int n = 4;
        for (int i = 1; i <= n; i++) {            // square: n stars in each row
            for (int j = 1; j <= n; j++) System.out.print("* ");
            System.out.println();
        }
        System.out.println();
        for (int i = 1; i <= n; i++) {            // triangle: i stars in row i
            for (int j = 1; j <= i; j++) System.out.print("* ");
            System.out.println();
        }
        System.out.println();
        for (int i = n; i >= 1; i--) {            // inverted: start from n and go down
            for (int j = 1; j <= i; j++) System.out.print("* ");
            System.out.println();
        }
    }
}
```

Output:

```text
* * * *
* * * *
* * * *
* * * *

*
* *
* * *
* * * *

* * * *
* * *
* *
*
```

## 2. Pyramid

```java
public class Pyramid {
    public static void main(String[] args) {
        int n = 4;
        for (int i = 1; i <= n; i++) {
            for (int s = 1; s <= n - i; s++) System.out.print(" ");
            for (int j = 1; j <= 2 * i - 1; j++) System.out.print("*");
            System.out.println();
        }
    }
}
```

Output:

```text
   *
  ***
 *****
*******
```

## 3. Diamond = pyramid + upside-down pyramid

```java
public class Diamond {
    static void row(int spaces, int stars) {       // a method removes repeated loops
        for (int s = 0; s < spaces; s++) System.out.print(" ");
        for (int j = 0; j < stars; j++) System.out.print("*");
        System.out.println();
    }

    public static void main(String[] args) {
        int n = 4;
        for (int i = 1; i <= n; i++) row(n - i, 2 * i - 1);
        for (int i = n - 1; i >= 1; i--) row(n - i, 2 * i - 1);   // n-1: don't repeat the middle
    }
}
```

Output:

```text
   *
  ***
 *****
*******
 *****
  ***
   *
```

## 4. Number triangles

```java
public class NumberTriangles {
    public static void main(String[] args) {
        int n = 4;
        for (int i = 1; i <= n; i++) {              // print j: 1 2 3
            for (int j = 1; j <= i; j++) System.out.print(j + " ");
            System.out.println();
        }
        System.out.println();
        for (int i = 1; i <= n; i++) {              // print i: the same number in a row
            for (int j = 1; j <= i; j++) System.out.print(i + " ");
            System.out.println();
        }
        System.out.println();
        int count = 1;                              // Floyd's triangle: keep counting
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= i; j++) System.out.print(count++ + " ");
            System.out.println();
        }
    }
}
```

Output:

```text
1
1 2
1 2 3
1 2 3 4

1
2 2
3 3 3
4 4 4 4

1
2 3
4 5 6
7 8 9 10
```

## 5. Alphabet triangle

```java
public class AlphabetTriangle {
    public static void main(String[] args) {
        int n = 4;
        for (int i = 0; i < n; i++) {
            for (int j = 0; j <= i; j++) System.out.print((char) ('A' + j) + " ");
            System.out.println();
        }
    }
}
```

Output:

```text
A
A B
A B C
A B C D
```

## 6. Hollow square and X
**Idea for hollow shapes:** go through every cell and use an `if` to decide between a star and a space.

```java
public class HollowAndX {
    public static void main(String[] args) {
        int n = 5;
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                boolean border = i == 0 || i == n - 1 || j == 0 || j == n - 1;
                System.out.print(border ? "*" : ".");     // "." shows the empty cells
            }
            System.out.println();
        }
        System.out.println();
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                boolean diagonal = i == j || i + j == n - 1;
                System.out.print(diagonal ? "*" : ".");
            }
            System.out.println();
        }
    }
}
```

Output:

```text
*****
*...*
*...*
*...*
*****

*...*
.*.*.
..*..
.*.*.
*...*
```

Remember `i == j` (main diagonal) and `i + j == n - 1` (other diagonal). You will use them again in matrix problems.

## 7. Palindrome number pyramid

Each row has spaces, then numbers going up, then numbers going down.

```java
public class PalindromePyramid {
    public static void main(String[] args) {
        int n = 4;
        for (int i = 1; i <= n; i++) {
            for (int s = 1; s <= n - i; s++) System.out.print(" ");
            for (int j = 1; j <= i; j++) System.out.print(j);
            for (int j = i - 1; j >= 1; j--) System.out.print(j);
            System.out.println();
        }
    }
}
```

Output:

```text
   1
  121
 12321
1234321
```

## 8. Butterfly
Table for `n = 4`: stars on the left = `i`, the gap = `2 * (n - i)`, stars on the right = `i`.

```java
public class Butterfly {
    static void row(int n, int i) {
        for (int j = 0; j < i; j++) System.out.print("*");
        for (int j = 0; j < 2 * (n - i); j++) System.out.print(" ");
        for (int j = 0; j < i; j++) System.out.print("*");
        System.out.println();
    }

    public static void main(String[] args) {
        int n = 4;
        for (int i = 1; i <= n; i++) row(n, i);
        for (int i = n - 1; i >= 1; i--) row(n, i);
    }
}
```

Output:

```text
*      *
**    **
***  ***
********
***  ***
**    **
*      *
```

## 9. Concentric number square (a hard one)

**Idea:** the number depends on the distance to the nearest edge. Value = `n - (smallest distance to any of the 4 edges)`.

```java
public class ConcentricSquare {
    public static void main(String[] args) {
        int n = 4;
        int size = 2 * n - 1;
        for (int i = 0; i < size; i++) {
            for (int j = 0; j < size; j++) {
                int top = i, left = j, bottom = size - 1 - i, right = size - 1 - j;
                int nearest = Math.min(Math.min(top, bottom), Math.min(left, right));
                System.out.print((n - nearest) + " ");
            }
            System.out.println();
        }
    }
}
```

Output:

```text
4 4 4 4 4 4 4
4 3 3 3 3 3 4
4 3 2 2 2 3 4
4 3 2 1 2 3 4
4 3 2 2 2 3 4
4 3 3 3 3 3 4
4 4 4 4 4 4 4
```

## Try yourself
1. A right-aligned triangle. *(Spaces `n - i`, stars `i`.)*
2. A hollow pyramid. *(A star only at the first or last position of the row, or in the last row.)*
3. Pascal's triangle. *(Next value = `value * (i - j) / (j + 1)`, starting each row at 1, with i and j from 0.)*
4. A triangle of 0s and 1s. *(Print `(i + j) % 2`.)*
