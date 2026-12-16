# 16 – Recursion

**Recursion** is a method calling itself on a **smaller** problem.

Every recursive method needs:
1. **Base case**: when to stop. Without it you get `StackOverflowError`.
2. **Recursive case**: call itself with something smaller.

## 1. What happens in memory

```
fact(4)
 └─ 4 * fact(3)
         └─ 3 * fact(2)
                 └─ 2 * fact(1)
                         └─ 1            ← base case
                 = 2 * 1 = 2
         = 3 * 2 = 6
 = 4 * 6 = 24                            ← answers come back up
```

```java
public class RecursionBasics {
    static int fact(int n) {
        if (n <= 1) return 1;
        return n * fact(n - 1);
    }

    static void down(int n) {
        if (n == 0) return;
        System.out.print(n + " ");      // work BEFORE the call: 3 2 1
        down(n - 1);
    }

    static void up(int n) {
        if (n == 0) return;
        up(n - 1);
        System.out.print(n + " ");      // work AFTER the call: 1 2 3
    }

    public static void main(String[] args) {
        System.out.println(fact(4));
        down(3);
        System.out.println();
        up(3);
        System.out.println();
    }
}
```

Output:

```text
24
3 2 1
1 2 3
```

**How to think:** trust that the smaller call works. Only ask, "If I already have the answer for n - 1, how do I get the answer for n?"

## 2. Small solved examples

```java
public class RecursionExamples {
    static int digitSum(int n) {
        if (n == 0) return 0;
        return n % 10 + digitSum(n / 10);
    }

    static String reverse(String s) {
        if (s.isEmpty()) return "";
        return reverse(s.substring(1)) + s.charAt(0);    // reverse the rest, then add the first letter
    }

    static int fib(int n) {                // two calls: O(2^n), slow
        if (n <= 1) return n;
        return fib(n - 1) + fib(n - 2);
    }

    static long power(long x, int n) {     // halves n each time: O(log n)
        if (n == 0) return 1;
        long half = power(x, n / 2);
        return n % 2 == 0 ? half * half : half * half * x;
    }

    public static void main(String[] args) {
        System.out.println(digitSum(1234) + " " + reverse("java") + " " + fib(7) + " " + power(2, 10));
    }
}
```

Output:

```text
10 avaj 13 1024
```

## Solved problem: Tower of Hanoi
Move n discs from A to C. Never place a bigger disc on a smaller one.

**Idea:** move n-1 discs out of the way to B, move the biggest to C, then move the n-1 discs onto it. Total moves = 2ⁿ - 1.

```java
public class Hanoi {
    static void move(int n, char from, char to, char help) {
        if (n == 0) return;
        move(n - 1, from, help, to);
        System.out.println("disc " + n + ": " + from + " -> " + to);
        move(n - 1, help, to, from);
    }

    public static void main(String[] args) {
        move(2, 'A', 'C', 'B');
    }
}
```

Output:

```text
disc 1: A -> B
disc 2: A -> C
disc 1: B -> C
```

## Recursion vs loop

| | Recursion | Loop |
|---|---|---|
| Memory | Uses a stack frame per call | Constant |
| Best for | Trees, backtracking, divide and conquer | Simple repetition |

## Try yourself
1. Find the sum of an array using recursion.
2. Check whether a string is a palindrome using recursion.
3. Count the ways to climb n stairs taking 1 or 2 steps. *(Same as Fibonacci. 4 stairs → 5 ways)*
