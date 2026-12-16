# 10 – Methods

A **method** is a named block of code that you can reuse.

```java
static int add(int a, int b) {     // return type, name, parameters
    return a + b;                  // sends the answer back
}
int result = add(3, 4);            // call it with arguments
```

| Part | Meaning |
|---|---|
| `static` | Call it without an object. Needed when `main` calls it directly |
| `int` | Type of the answer. Use `void` if there is none |
| `return` | Ends the method immediately |

## 1. Java is always pass by value
The method receives a **copy**.
- For a primitive, it gets a copy of the value, so the original does **not** change.
- For an array or object, it gets a copy of the **address**. Both point to the same object, so changes **inside** it are visible outside.

```java
public class PassByValue {
    static void changeNumber(int x) { x = 99; }
    static void changeArray(int[] a) { a[0] = 99; }
    static void replaceArray(int[] a) { a = new int[]{7, 7}; }   // only the copy now points elsewhere

    public static void main(String[] args) {
        int n = 5;
        int[] arr = {1, 2};
        changeNumber(n);
        changeArray(arr);
        replaceArray(arr);
        System.out.println(n + " " + arr[0]);
    }
}
```

Output:

```text
5 99
```

## 2. Method overloading
Same name, different parameters. The compiler chooses by looking at the arguments. Changing **only the return type** is not overloading and does not compile.

```java
public class Overloading {
    static int add(int a, int b) { return a + b; }
    static double add(double a, double b) { return a + b; }
    static int add(int a, int b, int c) { return a + b + c; }

    public static void main(String[] args) {
        System.out.println(add(1, 2) + " " + add(1.5, 2.5) + " " + add(1, 2, 3));
    }
}
```

Output:

```text
3 4.0 6
```

## 3. Varargs: any number of arguments

```java
public class Varargs {
    static int sum(int... nums) {       // nums is an int[]
        int s = 0;
        for (int n : nums) s += n;
        return s;
    }

    public static void main(String[] args) {
        System.out.println(sum() + " " + sum(5) + " " + sum(1, 2, 3, 4));
    }
}
```

Output:

```text
0 5 10
```

## Solved problem: print all Armstrong numbers from 1 to 1000
Small methods make big problems easy: each method does one job.

```java
public class ArmstrongRange {
    static int countDigits(int n) {
        int c = 0;
        while (n > 0) { c++; n /= 10; }
        return c;
    }

    static int power(int base, int exp) {
        int r = 1;
        for (int i = 0; i < exp; i++) r *= base;
        return r;
    }

    static boolean isArmstrong(int n) {
        int digits = countDigits(n), sum = 0;
        for (int t = n; t > 0; t /= 10) sum += power(t % 10, digits);
        return sum == n;
    }

    public static void main(String[] args) {
        for (int i = 1; i <= 1000; i++) {
            if (isArmstrong(i)) System.out.print(i + " ");
        }
        System.out.println();
    }
}
```

Output:

```text
1 2 3 4 5 6 7 8 9 153 370 371 407
```

## Try yourself
1. Write `static int max(int a, int b, int c)`.
2. Write `static boolean isVowel(char c)`.
3. Write `nCr(n, r)` using a `factorial` method.
