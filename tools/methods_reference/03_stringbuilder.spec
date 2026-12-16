@file 03_stringbuilder.md
# 03 – StringBuilder: Every Method

`StringBuilder` is a **mutable** sequence of characters. Unlike `String`, its methods change the same object, so building text in a loop is O(n) instead of O(n²).

- Inside, it keeps a `byte[]`/`char[]` buffer with spare room (**capacity**). When the buffer is full it allocates a bigger one (`old * 2 + 2`) and copies.
- **Not synchronized**: fast, meant for one thread. For the thread-safe twin see [StringBuffer](04_stringbuffer.md).
- `final class StringBuilder extends AbstractStringBuilder implements CharSequence, Comparable<StringBuilder>`.

```java
StringBuilder sb = new StringBuilder();
sb.append("Hi").append(' ').append(42);   // chaining: each call returns sb
String result = sb.toString();             // "Hi 42"
```

Every result below came from running the example on Java 23.

@include _builder_tables.inc

## Why not just use + ?

```java
String s = "";
for (int i = 0; i < n; i++) s += i;        // creates n String objects, copies again and again: O(n²)

StringBuilder sb = new StringBuilder();
for (int i = 0; i < n; i++) sb.append(i);  // one buffer, grows rarely: O(n)
String s2 = sb.toString();
```

The compiler already turns a single `a + b + c` expression into efficient code, so `+` is fine **outside loops**. Inside loops, use `StringBuilder`.

## Practice program

```java
public class BuilderPractice {
    public static void main(String[] args) {
        // build a comma-separated list without a trailing comma
        StringBuilder csv = new StringBuilder();
        for (int i = 1; i <= 5; i++) {
            if (csv.length() > 0) csv.append(", ");
            csv.append(i * i);
        }
        System.out.println(csv);

        // reverse each word
        StringBuilder out = new StringBuilder();
        for (String w : "java is fun".split(" ")) {
            out.append(new StringBuilder(w).reverse()).append(' ');
        }
        System.out.println(out.toString().trim());

        // compress "aaabbc" -> "a3b2c1"
        String s = "aaabbc";
        StringBuilder comp = new StringBuilder();
        for (int i = 0; i < s.length(); ) {
            int j = i;
            while (j < s.length() && s.charAt(j) == s.charAt(i)) j++;
            comp.append(s.charAt(i)).append(j - i);
            i = j;
        }
        System.out.println(comp);

        // backtracking style: add, recurse, remove
        StringBuilder path = new StringBuilder();
        for (char c : "abc".toCharArray()) {
            path.append(c);
            System.out.print(path + " ");
        }
        while (path.length() > 0) path.deleteCharAt(path.length() - 1);
        System.out.println("| empty again: " + path.isEmpty());

        // pattern printing
        for (int row = 1; row <= 3; row++) {
            System.out.println(new StringBuilder().repeat(' ', 3 - row).repeat("* ", row));
        }
    }
}
```

Output:

```text
1, 4, 9, 16, 25
avaj si nuf
a3b2c1
a ab abc | empty again: true
  * 
 * * 
* * * 
```

## Interview points
- `String` is immutable; `StringBuilder` is mutable and not thread-safe; `StringBuffer` is mutable and thread-safe (synchronized), so slower.
- `StringBuilder.equals` compares references. Compare contents with `sb1.toString().equals(sb2.toString())` or `sb1.compareTo(sb2) == 0`.
- Default capacity is 16; `new StringBuilder("abc")` has capacity 19.
- `delete(start, end)` and `substring(start, end)` use an exclusive end, like String.
- `reverse()`, `insert()`, `delete()` change the builder itself; `substring()` returns a new String and leaves the builder alone.
