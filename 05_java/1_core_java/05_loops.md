# 05 – Loops

## 1. The four loops

| Loop | Use it when |
|---|---|
| `for` | You know how many times |
| `while` | You don't know how many times; check first |
| `do-while` | It must run at least once; check last |
| for-each | You visit every element and don't need the index |

```java
public class Loops {
    public static void main(String[] args) {
        for (int i = 1; i <= 5; i++) {      // start; condition; step
            System.out.print(i + " ");
        }
        System.out.println();

        int n = 5;
        while (n > 0) {
            System.out.print(n + " ");
            n--;
        }
        System.out.println();

        int k = 10;
        do {
            System.out.println("runs once even though 10 < 5 is false");
        } while (k < 5);

        int[] a = {10, 20, 30};
        for (int x : a) {
            System.out.print(x + " ");
        }
        System.out.println();
    }
}
```

Output:

```text
1 2 3 4 5
5 4 3 2 1
runs once even though 10 < 5 is false
10 20 30
```

```mermaid
flowchart TD
    A[int i = 1] --> B{i <= 5 ?}
    B -- yes --> C[loop body]
    C --> D[i++]
    D --> B
    B -- no --> E[exit]
```

## 2. break and continue
- `break` leaves the loop.
- `continue` skips to the next round.

```java
public class BreakContinue {
    public static void main(String[] args) {
        for (int i = 1; i <= 10; i++) {
            if (i == 3) continue;    // skip 3
            if (i == 7) break;       // stop at 7
            System.out.print(i + " ");
        }
        System.out.println();
    }
}
```

Output:

```text
1 2 4 5 6
```

## 3. Nested loops
For **each** round of the outer loop, the inner loop runs **completely**. This is the base for patterns, 2D arrays and brute-force pairs.

```java
public class Nested {
    public static void main(String[] args) {
        for (int i = 1; i <= 3; i++) {
            for (int j = 1; j <= 4; j++) {
                System.out.print("(" + i + "," + j + ") ");
            }
            System.out.println();
        }
    }
}
```

Output:

```text
(1,1) (1,2) (1,3) (1,4)
(2,1) (2,2) (2,3) (2,4)
(3,1) (3,2) (3,3) (3,4)
```

## 4. Common loop recipes

| Goal | Start with | In the loop |
|---|---|---|
| Sum | `sum = 0` | `sum += x` |
| Product, factorial | `p = 1` | `p *= x` |
| Count | `count = 0` | `count++` when the condition is true |
| Maximum | `max = first value` | `if (x > max) max = x` |
| Search | `found = false` | set to true, then `break` |

## Solved problem 1: factorial

```java
public class Factorial {
    public static void main(String[] args) {
        int n = 5;
        long fact = 1;               // long, because factorials grow fast
        for (int i = 2; i <= n; i++) {
            fact *= i;
        }
        System.out.println(fact);
    }
}
```

Output:

```text
120
```

`int` holds only up to 12!, and `long` only up to 20!.

## Solved problem 2: Fibonacci series

**Idea:** each number is the sum of the previous two. Keep only those two.

```java
public class Fibonacci {
    public static void main(String[] args) {
        int a = 0, b = 1;
        for (int i = 1; i <= 8; i++) {
            System.out.print(a + " ");
            int next = a + b;
            a = b;
            b = next;
        }
        System.out.println();
    }
}
```

Output:

```text
0 1 1 2 3 5 8 13
```

## Try yourself
1. Print the multiplication table of 7.
2. Find the sum of even numbers from 1 to 100. *(Answer: 2550)*
3. FizzBuzz: print Fizz for multiples of 3, Buzz for 5 and FizzBuzz for both. *(Check both first.)*
