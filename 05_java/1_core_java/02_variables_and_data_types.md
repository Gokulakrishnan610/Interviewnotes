# 02 – Variables and Data Types

A **variable** is a named box in memory. The **data type** says what can go in the box.

```java
int age = 21;      // type name = value;
```

## 1. Two families of types

```mermaid
flowchart TD
    T[Data types] --> P[Primitive<br/>stores the value itself]
    T --> R[Reference<br/>stores the address of an object]
    P --> I[byte short int long]
    P --> F[float double]
    P --> C[char]
    P --> B[boolean]
    R --> S[String, arrays, classes, interfaces]
```

## 2. The 8 primitive types

| Type | Size | Range | Example |
|---|---|---|---|
| `byte` | 1 byte | -128 to 127 | `byte b = 100;` |
| `short` | 2 bytes | -32,768 to 32,767 | `short s = 20000;` |
| `int` | 4 bytes | about ±2.1 billion (2 × 10⁹) | `int i = 100000;` |
| `long` | 8 bytes | about ±9.2 × 10¹⁸ | `long l = 9876543210L;` |
| `float` | 4 bytes | about 7 digits | `float f = 3.14f;` |
| `double` | 8 bytes | about 15 digits | `double d = 3.14159;` |
| `char` | 2 bytes | 0 to 65,535 (Unicode) | `char c = 'A';` |
| `boolean` | depends on the JVM | true / false | `boolean ok = true;` |

Remember: `long` needs `L`, `float` needs `f`, `char` uses **single** quotes and `String` uses **double** quotes.

```java
public class Types {
    public static void main(String[] args) {
        int marks = 95;
        long phone = 9876543210L;
        double price = 99.50;
        char grade = 'A';
        boolean passed = true;
        String name = "Priya";      // String is a class, not a primitive
        System.out.println(marks + " " + phone + " " + price + " " + grade + " " + passed + " " + name);
        System.out.println("int max = " + Integer.MAX_VALUE);
        System.out.println("int min = " + Integer.MIN_VALUE);
    }
}
```

Output:

```text
95 9876543210 99.5 A true Priya
int max = 2147483647
int min = -2147483648
```

## 3. Type casting

```
Widening (automatic, safe):    byte → short → int → long → float → double
Narrowing (manual, may lose):  double → int   needs (int)
```

```java
public class Casting {
    public static void main(String[] args) {
        int a = 10;
        double d = a;            // widening: automatic
        double pi = 3.99;
        int cut = (int) pi;      // narrowing: the decimal part is cut, not rounded
        byte b = (byte) 130;     // 130 does not fit, so it wraps around
        System.out.println(d + " " + cut + " " + b);

        System.out.println(5 / 2);            // int / int = int
        System.out.println(5 / 2.0);          // one double makes the answer double
        System.out.println((double) 5 / 2);   // cast first, then divide
    }
}
```

Output:

```text
10.0 3 -126
2
2.5
2.5
```

## 4. Overflow (a common trap)

```java
public class Overflow {
    public static void main(String[] args) {
        int max = Integer.MAX_VALUE;
        System.out.println(max + 1);             // wraps to the smallest int

        int x = 100000;
        System.out.println(x * x);               // wrong: int overflow
        System.out.println((long) x * x);        // correct
    }
}
```

Output:

```text
-2147483648
1410065408
10000000000
```

**Rule:** if an answer can go past about 2 × 10⁹, use `long`.

## 5. Constants, wrappers and `var`

```java
final double PI = 3.14159;     // final = cannot be changed
Integer obj = 5;               // autoboxing: int → Integer
int value = obj;               // unboxing: Integer → int
int n = Integer.parseInt("42");        // String → int
String s = String.valueOf(42);         // int → String
```

Each primitive has a **wrapper class**: `int`→`Integer`, `char`→`Character`, `double`→`Double` and so on. Collections such as `ArrayList` can only store objects, so they need wrappers: `ArrayList<Integer>`.

## 6. Default values and scope
- **Fields** (variables in a class) get defaults: `0`, `0.0`, `false`, `null`.
- **Local variables** (inside a method) get **no** default. You must assign a value before using them.

## Solved problem: swap two numbers

```java
public class Swap {
    public static void main(String[] args) {
        int a = 5, b = 9;

        int temp = a;      // way 1: third variable (clearest)
        a = b;
        b = temp;
        System.out.println(a + " " + b);

        a = a + b;         // way 2: no third variable. a = 14
        b = a - b;         // b = 14 - 5 = 9
        a = a - b;         // a = 14 - 9 = 5
        System.out.println(a + " " + b);
    }
}
```

Output:

```text
9 5
5 9
```

## Interview questions
1. **Why is `char` 2 bytes in Java?** It uses Unicode (UTF-16), not just ASCII.
2. **Primitive vs reference?** A primitive holds the value. A reference holds an object's address and can be `null`.
3. **Why is `float f = 3.14;` an error?** `3.14` is a `double`, and narrowing needs `f` or a cast.
4. **`int` vs `Integer`?** A primitive vs an object. `Integer` can be `null` and can go into collections.
5. **What does `0.1 + 0.2` give?** `0.30000000000000004`, because binary cannot store 0.1 exactly. Use `BigDecimal` for money.

## Try yourself
1. Convert 37.5°C to Fahrenheit (`F = C * 9 / 5 + 32`).
2. Convert 3670 seconds to hours, minutes and seconds. *(Answer: 1 h 1 m 10 s. Use `/` and `%`.)*
