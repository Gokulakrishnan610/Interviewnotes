# 04 – Conditions: if, else, switch

## 1. if / else if / else
Java checks from top to bottom and runs only the **first** true block.

```java
public class Grade {
    public static void main(String[] args) {
        int marks = 76;
        if (marks >= 90) {
            System.out.println("A");
        } else if (marks >= 75) {
            System.out.println("B");
        } else if (marks >= 50) {
            System.out.println("C");
        } else {
            System.out.println("Fail");
        }
    }
}
```

Output:

```text
B
```

## 2. switch
Use it when you compare **one value** with many fixed options. It works with `int`, `char`, `String` and `enum`, but not with `long`, `double` or `boolean` in ordinary Java.

```java
public class Calculator {
    public static void main(String[] args) {
        int a = 12, b = 4;
        char op = '/';
        switch (op) {
            case '+':
                System.out.println(a + b);
                break;
            case '-':
                System.out.println(a - b);
                break;
            case '*':
                System.out.println(a * b);
                break;
            case '/':
                if (b == 0) {
                    System.out.println("Cannot divide by zero");
                } else {
                    System.out.println(a / b);
                }
                break;
            default:
                System.out.println("Invalid operator");
        }
    }
}
```

Output:

```text
3
```

**Without `break`**, Java continues into the next case. This is called **fall-through**.

| | if-else | switch |
|---|---|---|
| Good for | Ranges and complex conditions | One value, many exact matches |
| Example | `marks >= 75` | day 1, 2, 3 … |

## Solved problem 1: leap year

**Rule:** divisible by 400, **or** divisible by 4 but not by 100.

```java
public class LeapYear {
    public static void main(String[] args) {
        int[] years = {2024, 2023, 1900, 2000};
        for (int y : years) {
            boolean leap = (y % 400 == 0) || (y % 4 == 0 && y % 100 != 0);
            System.out.println(y + " " + leap);
        }
    }
}
```

Output:

```text
2024 true
2023 false
1900 false
2000 true
```

## Solved problem 2: largest of three numbers

```java
public class LargestOfThree {
    public static void main(String[] args) {
        int a = 12, b = 45, c = 30;
        int max = a;             // assume the first is the largest
        if (b > max) max = b;
        if (c > max) max = c;
        System.out.println(max);
    }
}
```

Output:

```text
45
```

"Assume the first, then improve" is the same idea you will use to find the maximum of an array.

## Try yourself
1. Check whether three sides can form a triangle. *(Each pair's sum must be greater than the third side.)*
2. Print the number of days in a month using `switch`.
3. Check whether a number is positive, negative or zero.
