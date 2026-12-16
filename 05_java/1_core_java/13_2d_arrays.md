# 13 – 2D Arrays (Matrix)

A 2D array is an **array of arrays**: rows and columns.

```
            col 0  col 1  col 2
   row 0  [   1      2      3  ]       a[1][2] = 6
   row 1  [   4      5      6  ]       a.length    = number of rows
   row 2  [   7      8      9  ]       a[0].length = number of columns
```

```java
public class MatrixBasics {
    public static void main(String[] args) {
        int[][] a = {{1, 2, 3}, {4, 5, 6}, {7, 8, 9}};
        int main = 0, other = 0, n = a.length;
        for (int i = 0; i < n; i++) {
            int rowSum = 0;
            for (int j = 0; j < a[i].length; j++) {
                System.out.print(a[i][j] + " ");
                rowSum += a[i][j];
            }
            System.out.println("| " + rowSum);
            main += a[i][i];              // main diagonal: row == col
            other += a[i][n - 1 - i];     // other diagonal
        }
        System.out.println(main + " " + other);
    }
}
```

Output:

```text
1 2 3 | 6
4 5 6 | 15
7 8 9 | 24
15 15
```

To read a column, fix `j` and loop over `i`. A **jagged array** has rows of different lengths: `int[][] j = {{1}, {2, 3}};`

## Solved problem 1: transpose and rotate 90° clockwise
**Transpose** turns rows into columns. **Rotate 90°** = transpose, then reverse each row.

```
1 2 3      transpose     1 4 7     reverse rows     7 4 1
4 5 6      ─────────►    2 5 8     ───────────►     8 5 2
7 8 9                    3 6 9                      9 6 3
```

```java
import java.util.Arrays;

public class RotateMatrix {
    public static void main(String[] args) {
        int[][] a = {{1, 2, 3}, {4, 5, 6}, {7, 8, 9}};
        int n = a.length;
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {     // i + 1: swap each pair only once
                int t = a[i][j];
                a[i][j] = a[j][i];
                a[j][i] = t;
            }
        }
        for (int[] row : a) {
            for (int l = 0, r = n - 1; l < r; l++, r--) {
                int t = row[l];
                row[l] = row[r];
                row[r] = t;
            }
        }
        for (int[] row : a) System.out.println(Arrays.toString(row));
    }
}
```

Output:

```text
[7, 4, 1]
[8, 5, 2]
[9, 6, 3]
```

## Solved problem 2: spiral order
Keep four walls. Walk along one wall, then move that wall inwards.

```java
public class Spiral {
    public static void main(String[] args) {
        int[][] a = {{1, 2, 3, 4}, {5, 6, 7, 8}, {9, 10, 11, 12}};
        int top = 0, bottom = a.length - 1, left = 0, right = a[0].length - 1;
        while (top <= bottom && left <= right) {
            for (int j = left; j <= right; j++) System.out.print(a[top][j] + " ");
            top++;
            for (int i = top; i <= bottom; i++) System.out.print(a[i][right] + " ");
            right--;
            if (top <= bottom) {              // is there still a row left?
                for (int j = right; j >= left; j--) System.out.print(a[bottom][j] + " ");
                bottom--;
            }
            if (left <= right) {              // is there still a column left?
                for (int i = bottom; i >= top; i--) System.out.print(a[i][left] + " ");
                left++;
            }
        }
        System.out.println();
    }
}
```

Output:

```text
1 2 3 4 8 12 11 10 9 5 6 7
```

## Solved problem 3: matrix multiplication
Possible only if **columns of A = rows of B**. Each cell = a row of A × a column of B.

```java
import java.util.Arrays;

public class MultiplyMatrix {
    public static void main(String[] args) {
        int[][] a = {{1, 2}, {3, 4}};
        int[][] b = {{5, 6}, {7, 8}};
        int[][] c = new int[a.length][b[0].length];
        for (int i = 0; i < a.length; i++)
            for (int j = 0; j < b[0].length; j++)
                for (int k = 0; k < b.length; k++)
                    c[i][j] += a[i][k] * b[k][j];
        for (int[] row : c) System.out.println(Arrays.toString(row));
    }
}
```

Output:

```text
[19, 22]
[43, 50]
```

## Try yourself
1. Find the largest element of each row.
2. Print the border elements only.
3. Check whether a matrix is symmetric. *(`a[i][j] == a[j][i]`)*
4. Set the whole row and column to 0 wherever there is a 0. *(Mark rows and columns first, then change.)*
