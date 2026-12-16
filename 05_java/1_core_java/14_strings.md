# 14 – Strings

A `String` is an object that holds text. It is **immutable**: it can never change after it is created. Methods such as `toUpperCase()` return a **new** String.

## 1. The String pool and `==` vs `equals`

```
String a = "hi";              ┌── String pool ──┐
String b = "hi";              │   "hi"  ◄── a, b │    same object
String c = new String("hi");  └─────────────────┘
                               "hi"  ◄── c             a separate object on the heap
```

```java
public class StringEquality {
    public static void main(String[] args) {
        String a = "hi", b = "hi", c = new String("hi");
        System.out.println(a == b);         // same object in the pool
        System.out.println(a == c);         // different objects
        System.out.println(a.equals(c));    // same content
        a.toUpperCase();                    // the result is thrown away
        System.out.println(a);
        a = a.toUpperCase();                // keep the new String
        System.out.println(a);
    }
}
```

Output:

```text
true
false
true
hi
HI
```

**Rule:** always compare Strings with `equals()`. `==` compares addresses.

**Why immutable?** The pool can share Strings safely, they are safe across threads, and they make reliable `HashMap` keys.

## 2. Important methods

```java
public class StringMethods {
    public static void main(String[] args) {
        String s = "Hello World";
        System.out.println(s.length() + " " + s.charAt(4));
        System.out.println(s.substring(6) + " " + s.substring(0, 5));   // the end index is not included
        System.out.println(s.indexOf('o') + " " + s.lastIndexOf('o') + " " + s.indexOf('z'));
        System.out.println(s.contains("World") + " " + s.startsWith("He"));
        System.out.println(s.replace('l', 'L'));
        System.out.println("  trim me ".trim() + "|");
        System.out.println("apple".compareTo("banana"));   // negative: apple comes first
        String[] parts = "a,b,c".split(",");
        System.out.println(parts.length + " " + String.join("-", parts));
        char[] arr = "dcba".toCharArray();
        java.util.Arrays.sort(arr);
        System.out.println(new String(arr));
    }
}
```

Output:

```text
11 o
World Hello
4 7 -1
true true
HeLLo WorLd
trim me|
-1
3 a-b-c
abcd
```

Note: an array has `length` (no brackets), but a String has `length()`.

## 3. StringBuilder: text that can change
`s += "x"` in a loop creates a new String every time, so building n characters costs O(n²). `StringBuilder` changes the same object, so it costs O(n).

```java
public class BuilderDemo {
    public static void main(String[] args) {
        StringBuilder sb = new StringBuilder("abc");
        sb.append("de");
        sb.insert(0, "X");
        sb.setCharAt(1, 'Z');
        sb.deleteCharAt(2);
        System.out.println(sb);
        System.out.println(sb.reverse().toString());
    }
}
```

Output:

```text
XZcde
edcZX
```

| | String | StringBuilder | StringBuffer |
|---|---|---|---|
| Can change? | No | Yes | Yes |
| Thread-safe? | Yes (immutable) | No | Yes (synchronized) |
| Speed for many edits | Slow | Fastest | Slower than StringBuilder |

## Solved problem: palindrome string
Compare both ends and move inwards.

```java
public class PalindromeString {
    static boolean isPalindrome(String s) {
        int l = 0, r = s.length() - 1;
        while (l < r) {
            if (s.charAt(l) != s.charAt(r)) return false;
            l++;
            r--;
        }
        return true;
    }

    public static void main(String[] args) {
        System.out.println(isPalindrome("madam") + " " + isPalindrome("java"));
    }
}
```

Output:

```text
true false
```

## Interview questions
1. **How many objects does `new String("hi")` create?** Up to two: one in the pool (if it isn't there already) and one on the heap.
2. **What does `intern()` do?** It returns the pool version of the String.
3. **StringBuilder vs StringBuffer?** StringBuffer is synchronized, so it is thread-safe but slower.

**Full reference:** Every String, StringBuilder and StringBuffer method with examples: [String](../5_java_methods_reference/02_string.md), [StringBuilder](../5_java_methods_reference/03_stringbuilder.md), [StringBuffer](../5_java_methods_reference/04_stringbuffer.md).
