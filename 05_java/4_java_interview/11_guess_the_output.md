# 11 – Guess the Output

Cover the answer, say yours aloud **with the reason**, then check. All answers were checked by running the code on Java 23. More output questions with classes are in [03 OOP tricky questions](03_oop_tricky_questions.md) and [05 Exceptions](05_exceptions.md).

## Strings and operators

**1.**
```java
System.out.println(1 + 2 + "3" + 4 + 5);
```
**Answer:** `3345`. Left to right: `1 + 2 = 3` (numbers), then `3 + "3" = "33"` (now a String), then `"334"`, `"3345"`.

**2.**
```java
System.out.println('a' + 'b');
System.out.println((char) ('a' + 1));
System.out.println("" + 'a' + 'b');
```
**Answer:** `195`, `b`, `ab`. Two `char`s add as numbers (97 + 98). Casting 98 back gives `b`. Starting with `""` makes it string joining.

**3.**
```java
System.out.println(0.1 + 0.2 == 0.3);
System.out.println(0.1f + 0.2f == 0.3f);
```
**Answer:** `false`, then `true`. `0.1` and `0.2` can't be stored exactly in binary; the `double` sum is `0.30000000000000004`. With `float` the rounding happens to land on the same value. Lesson: never compare decimals with `==`; use `Math.abs(a - b) < 1e-9`, or `BigDecimal` for money.

**4.**
```java
System.out.println(10 / 3 + " " + 10 % 3 + " " + -10 % 3 + " " + 10.0 / 0);
```
**Answer:** `3 1 -1 Infinity`. Integer division drops the decimal. The sign of `%` follows the **left** number. Dividing a `double` by 0 gives `Infinity`, not an exception.

**5.**
```java
System.out.println(10 / 0);
```
**Answer:** `ArithmeticException: / by zero`. Integer division by zero throws.

**6.**
```java
int i = 5;
i = i++ + ++i;
System.out.println(i);
```
**Answer:** `12`. `i++` gives 5 (then i = 6); `++i` makes i = 7 and gives 7; 5 + 7 = 12.

**7.**
```java
int x = 10;
x += x++ + ++x;
System.out.println(x);
```
**Answer:** `32`. `x += expr` is `x = x + expr` with the **old** x (10) saved first. `x++` gives 10 (x = 11), `++x` gives 12. So 10 + (10 + 12) = 32.

**8.**
```java
byte b = 127;
b++;
System.out.println(b);
```
**Answer:** `-128`. Overflow wraps around. (`b++` and `b += 1` compile because they include a hidden cast; `b = b + 1` doesn't compile.)

**9.**
```java
System.out.println(Integer.MAX_VALUE + 1);
```
**Answer:** `-2147483648` (`Integer.MIN_VALUE`). Silent overflow. Use `Math.addExact` to get an exception instead.

**10.**
```java
long l = 1_000_000 * 1_000_000;
System.out.println(l);
```
**Answer:** `-727379968`. Both are `int`, so the multiplication overflows **before** it's stored in the `long`. Fix: `1_000_000L * 1_000_000`.

**11.**
```java
String s1 = "hello";
String s2 = s1.toUpperCase().toLowerCase();
System.out.println(s1 == s2);
System.out.println(s1.equals(s2));
```
**Answer:** `false`, `true`. String methods that change text return **new** objects, not pool objects.

**12.**
```java
String s = "abc";
s.concat("def");
System.out.println(s);
```
**Answer:** `abc`. Strings are immutable; the result of `concat` was thrown away. Needs `s = s.concat("def");`.

**13.**
```java
System.out.println("Java".substring(1, 3) + " " + "Java".indexOf('a') + " " + "Java".lastIndexOf('a'));
```
**Answer:** `av 1 3`. `substring(start, end)` excludes `end`.

**14.**
```java
StringBuilder sb = new StringBuilder("ab");
StringBuilder sb2 = sb;
sb2.append("c");
System.out.println(sb);
```
**Answer:** `abc`. Both variables point to the **same** mutable object.

**15.**
```java
char c = 'A';
c += 2;
System.out.println(c);
```
**Answer:** `C`. Compound assignment casts back to `char`.

**16.**
```java
System.out.println(5 & 3);    // 101 & 011
System.out.println(5 | 3);
System.out.println(5 ^ 3);
System.out.println(5 << 1);
System.out.println(-8 >> 1);
System.out.println(-8 >>> 28);
```
**Answer:** `1`, `7`, `6`, `10`, `-4`, `15`. `>>` keeps the sign; `>>>` fills with zeros, so a negative number becomes a large positive one.

**17.**
```java
System.out.println(Math.round(-2.5) + " " + Math.round(2.5));
System.out.println(Math.floor(-2.5) + " " + Math.ceil(-2.5));
```
**Answer:** `-2 3`, then `-3.0 -2.0`. `Math.round` rounds half **up** (towards positive infinity): `floor(x + 0.5)`.

**18.**
```java
System.out.println(true ? 1 : 2.0);
```
**Answer:** `1.0`. Both sides of `?:` are promoted to a common type (`double`).

## Wrappers and collections

**19.**
```java
Integer n1 = 1000, n2 = 1000;
System.out.println(n1 <= n2 && n1 >= n2 && n1 != n2);
```
**Answer:** `true`. `<=` and `>=` unbox and compare values; `!=` compares **references**, and 1000 is outside the −128..127 cache.

**20.**
```java
List<Integer> list = new ArrayList<>(List.of(10, 20, 30));
list.remove(1);
list.remove(Integer.valueOf(10));
System.out.println(list);
```
**Answer:** `[30]`. `remove(1)` removes the element at **index** 1 (20). `remove(Integer.valueOf(10))` removes the **value** 10.

**21.**
```java
Set<String> set = new HashSet<>();
System.out.println(set.add("a") + " " + set.add("a"));
Map<String, Integer> map = new HashMap<>();
System.out.println(map.put("k", 1) + " " + map.put("k", 2));
```
**Answer:** `true false`, then `null 1`. `Set.add` returns whether it was added. `Map.put` returns the **old** value (null the first time).

**22.**
```java
int[] arr = new int[3];
System.out.println(arr[1]);
```
**Answer:** `0`. Array elements get default values (`0`, `false`, `null`), unlike local variables.

## Methods and exceptions

**23.**
```java
static void m(Object o) { System.out.println("Object"); }
static void m(String s) { System.out.println("String"); }
// call:
m(null);
```
**Answer:** `String`. `null` fits both; Java picks the **most specific** type. Adding `m(Integer i)` would make it a compile error (ambiguous).

**24.**
```java
static int f() {
    try { throw new RuntimeException(); }
    catch (Exception e) { return 1; }
    finally { System.out.println("F"); }
}
// call:
System.out.println(f());
```
**Answer:** `F` then `1`. `finally` runs before the method actually returns.

**25.**
```java
public static void main(String[] args) {
    String s = null;
    System.out.println(s + "!");
    System.out.println(s.length());
}
```
**Answer:** `null!`, then `NullPointerException`. String joining turns `null` into `"null"`; calling a method on `null` throws.

## How to practise
1. Copy a snippet into `jshell` (comes with the JDK; type `jshell` in a terminal) and run it after guessing.
2. Write down the **rule** behind every one you got wrong. The same rules come back in new snippets.
