# 03 – Operators and Input

## 1. Operators

| Group | Operators | Note |
|---|---|---|
| Arithmetic | `+ - * / %` | `%` gives the remainder |
| Relational | `== != > < >= <=` | Result is a boolean |
| Logical | `&& \|\| !` | Stop early (short-circuit) |
| Assignment | `= += -= *= /= %=` | `a += 5` means `a = a + 5` |
| Unary | `++ --` | Pre or post |
| Ternary | `condition ? x : y` | Short if-else |
| Bitwise | `& \| ^ ~ << >> >>>` | See file 07 |

### The two most useful operators in problem solving

```
n % 10   → last digit            1234 % 10 = 4
n / 10   → remove last digit     1234 / 10 = 123
n % 2    → 0 even, 1 odd
n % k    → always between 0 and k-1 (for positive n): useful for wrapping around
```

```java
public class Operators {
    public static void main(String[] args) {
        System.out.println(17 / 5 + " " + 17 % 5);
        System.out.println(-7 % 3);              // the sign follows the left number

        int a = 5;
        int b = a++;       // post: use first, then increase   b = 5, a = 6
        int c = ++a;       // pre: increase first, then use    a = 7, c = 7
        System.out.println(a + " " + b + " " + c);

        int x = 0;
        boolean r = (x != 0) && (10 / x > 1);   // left side false, so 10 / x never runs
        System.out.println(r);

        int big = (8 > 3) ? 8 : 3;
        System.out.println(big);
    }
}
```

Output:

```text
3 2
-1
7 5 7
false
8
```

### Precedence (high → low)
`()` → `++ -- !` → `* / %` → `+ -` → `< > <= >=` → `== !=` → `&&` → `||` → `?:` → `=`

When in doubt, use brackets.

## 2. Input with Scanner

```java
import java.util.Scanner;

public class Input {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int age = sc.nextInt();
        sc.nextLine();                    // eat the leftover Enter
        String name = sc.nextLine();
        System.out.println(name + " is " + age);
    }
}
```

Input: `21` then `Arun Kumar`

Output:

```text
Arun Kumar is 21
```

| Method | Reads |
|---|---|
| `nextInt()`, `nextLong()`, `nextDouble()` | One number |
| `next()` | One word |
| `nextLine()` | The whole line |
| `next().charAt(0)` | One character |

**Trap:** `nextInt()` leaves the Enter key behind. The next `nextLine()` reads that and returns an empty string, so add an extra `sc.nextLine()` in between.

## Solved problem: sum of the digits of a 3-digit number

**Idea:** take the last digit with `% 10`, then remove it with `/ 10`.

```java
public class DigitSum3 {
    public static void main(String[] args) {
        int n = 472;
        int last = n % 10;            // 2
        int middle = (n / 10) % 10;   // 47 % 10 = 7
        int first = n / 100;          // 4
        System.out.println(first + middle + last);
    }
}
```

Output:

```text
13
```

## Interview questions
1. **`&` vs `&&`?** `&&` skips the right side if the left is false. `&` always checks both.
2. **`i++` vs `++i`?** Use then increase, vs increase then use.
3. **`==` vs `=`?** Compare vs assign.

## Try yourself
1. Find the larger of two numbers using the ternary operator.
2. Check whether a number is even without `if`. *(Hint: print `n % 2 == 0`.)*
