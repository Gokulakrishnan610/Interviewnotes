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

## Constructors and capacity

Each row below starts from this setup:

```java
StringBuilder sb = new StringBuilder("Java");
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `new StringBuilder()` | Empty, starting capacity 16 | `new StringBuilder().capacity()` | `16` |
| `new StringBuilder(int capacity)` | Empty, with the capacity you choose | `new StringBuilder(100).capacity()` | `100` |
| `new StringBuilder(String s)` | Starts with s; capacity = 16 + s.length() | `new StringBuilder("Java").capacity()` | `20` |
| `new StringBuilder(CharSequence cs)` | Copy any CharSequence | `new StringBuilder(new StringBuilder("copy")).toString()` | `"copy"` |
| `int length()` | Number of chars stored now | `sb.length()` | `4` |
| `int capacity()` | Room before it must grow | `sb.capacity()` | `20` |
| `capacity growth` | When full it grows to (old * 2) + 2 | `StringBuilder g = new StringBuilder(); g.append("x".repeat(17));` | `g.capacity() = 34` |
| `void ensureCapacity(int min)` | Grow now if capacity < min | `StringBuilder e = new StringBuilder(); e.ensureCapacity(50);` | `e.capacity() = 50` |
| `void trimToSize()` | Shrink capacity to the length | `StringBuilder t = new StringBuilder(100); t.append("abc"); t.trimToSize();` | `t.capacity() = 3` |
| `void setLength(int n)` | Cut to n chars, or pad with '\0' | `StringBuilder c = new StringBuilder("Hello"); c.setLength(2);` | `c = "He"` |
| `setLength(0)` | Fast way to clear and reuse a builder | `StringBuilder z = new StringBuilder("old"); z.setLength(0);` | `z.length() = 0` |
| `boolean isEmpty()` | length() == 0 (Java 15) | `new StringBuilder().isEmpty()` | `true` |

## Adding text: append and insert

`append` and `insert` return the **same builder**, so calls can be chained.

Each row below starts from this setup:

```java
StringBuilder sb = new StringBuilder("Java");
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `append(String s)` | Add to the end | `sb.append(" 23");` | `sb = "Java 23"` |
| `append(char c)` | Add one char | `StringBuilder a = new StringBuilder("ab"); a.append('c');` | `a = "abc"` |
| `append(int / long / double / float / boolean)` | Numbers and booleans are added as text | `StringBuilder a = new StringBuilder(); a.append(1).append(2.5).append(true).append(7L);` | `a = "12.5true7"` |
| `append(char[] str)` | Add all chars of an array | `StringBuilder a = new StringBuilder(); a.append(new char[] {'h', 'i'});` | `a = "hi"` |
| `append(char[] str, int offset, int len)` | Add part of a char array | `StringBuilder a = new StringBuilder(); a.append(new char[] {'a', 'b', 'c', 'd'}, 1, 2);` | `a = "bc"` |
| `append(CharSequence s, int start, int end)` | Add part of another string | `StringBuilder a = new StringBuilder(); a.append("Hello", 1, 4);` | `a = "ell"` |
| `append(Object o)` | Adds o.toString() | `StringBuilder a = new StringBuilder(); a.append(List.of(1, 2));` | `a = "[1, 2]"` |
| `append(null String)` | null is added as the text "null" | `StringBuilder a = new StringBuilder("x"); a.append((String) null);` | `a = "xnull"` |
| `append(StringBuilder / StringBuffer)` | Add another builder's content | `StringBuilder a = new StringBuilder("A"); a.append(new StringBuilder("B"));` | `a = "AB"` |
| `appendCodePoint(int cp)` | Add a char from its Unicode number | `StringBuilder a = new StringBuilder(); a.appendCodePoint(65).appendCodePoint(9731);` | `a = "A☃"` |
| `repeat(CharSequence cs, int count)` | Append cs count times (Java 21) | `StringBuilder a = new StringBuilder("<"); a.repeat("=-", 3);` | `a = "<=-=-=-"` |
| `repeat(int codePoint, int count)` | Append one char count times (Java 21) | `StringBuilder a = new StringBuilder(); a.repeat('*', 5);` | `a = "*****"` |
| `insert(int offset, String s)` | Put text at a position (shifts the rest right) | `StringBuilder i = new StringBuilder("Jva"); i.insert(1, "a");` | `i = "Java"` |
| `insert(int offset, char / int / boolean / double ...)` | Any value, inserted as text | `StringBuilder i = new StringBuilder("ab"); i.insert(1, 42).insert(0, true);` | `i = "truea42b"` |
| `insert(0, x)` | Insert at the front (prepend) | `StringBuilder i = new StringBuilder("World"); i.insert(0, "Hello ");` | `i = "Hello World"` |
| `insert(int index, char[] str, int offset, int len)` | Part of a char array | `StringBuilder i = new StringBuilder("[]"); i.insert(1, new char[] {'x', 'y', 'z'}, 0, 2);` | `i = "[xy]"` |
| `insert(int dstOffset, CharSequence s, int start, int end)` | Part of another string | `StringBuilder i = new StringBuilder("--"); i.insert(1, "abcdef", 2, 4);` | `i = "-cd-"` |
| `insert past length` | Offset > length throws | `StringBuilder i = new StringBuilder("ab"); i.insert(5, "x");` | `throws StringIndexOutOfBoundsException` |

## Removing and changing

Each row below starts from this setup:

```java
StringBuilder sb = new StringBuilder("Hello World");
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `delete(int start, int end)` | Remove chars start..end-1 | `StringBuilder d = new StringBuilder("Hello World"); d.delete(5, 11);` | `d = "Hello"` |
| `delete(start, big end)` | end larger than length is allowed (clamped) | `StringBuilder d = new StringBuilder("Hello"); d.delete(2, 100);` | `d = "He"` |
| `deleteCharAt(int index)` | Remove one char | `StringBuilder d = new StringBuilder("Hello"); d.deleteCharAt(1);` | `d = "Hllo"` |
| `deleteCharAt(length() - 1)` | Remove the last char (common in backtracking) | `StringBuilder d = new StringBuilder("a,b,"); d.deleteCharAt(d.length() - 1);` | `d = "a,b"` |
| `replace(int start, int end, String s)` | Replace chars start..end-1 with s (lengths may differ) | `StringBuilder r = new StringBuilder("Hello World"); r.replace(6, 11, "Java");` | `r = "Hello Java"` |
| `reverse()` | Reverse the content in place | `StringBuilder r = new StringBuilder("abc"); r.reverse();` | `r = "cba"` |
| `reverse() with emoji` | Surrogate pairs stay correct | `StringBuilder r = new StringBuilder("a😀"); r.reverse();` | `r = "😀a"` |
| `setCharAt(int index, char c)` | Change one char | `StringBuilder r = new StringBuilder("cat"); r.setCharAt(0, 'b');` | `r = "bat"` |

## Reading and searching

Each row below starts from this setup:

```java
StringBuilder sb = new StringBuilder("banana");
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `char charAt(int index)` | Char at index | `sb.charAt(2)` | `'n'` |
| `int indexOf(String s)` | First position of s, -1 if absent | `sb.indexOf("an")` | `1` |
| `indexOf(String s, int from)` | Search from a position | `sb.indexOf("an", 2)` | `3` |
| `int lastIndexOf(String s)` | Last position | `sb.lastIndexOf("an")` | `3` |
| `lastIndexOf(String s, int from)` | Backwards from a position | `sb.lastIndexOf("an", 2)` | `1` |
| `String substring(int start)` | Copy from start to end, as a String | `sb.substring(3)` | `"ana"` |
| `substring(int start, int end)` | Copy start..end-1 | `sb.substring(1, 4)` | `"ana"` |
| `CharSequence subSequence(int start, int end)` | Same as substring | `sb.subSequence(0, 3)` | `"ban"` |
| `void getChars(int srcBegin, int srcEnd, char[] dst, int dstBegin)` | Copy chars into an array | `char[] dst = new char[3]; sb.getChars(0, 3, dst, 0);` | `dst = [b, a, n]` |
| `IntStream chars()` | Stream of chars | `sb.chars().filter(c -> c == 'a').count()` | `3L` |
| `IntStream codePoints()` | Stream of code points | `sb.codePoints().count()` | `6L` |
| `int codePointAt(int index)` | Unicode value at index | `sb.codePointAt(0)` | `98` |
| `int codePointBefore(int index)` | Unicode value before index | `sb.codePointBefore(1)` | `98` |
| `int codePointCount(int begin, int end)` | Real characters in a range | `sb.codePointCount(0, sb.length())` | `6` |
| `int offsetByCodePoints(int index, int offset)` | Index offset code points away | `sb.offsetByCodePoints(0, 2)` | `2` |

## Converting and comparing

Each row below starts from this setup:

```java
StringBuilder sb = new StringBuilder("abc");
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `String toString()` | The final String (a copy) | `sb.toString()` | `"abc"` |
| `int compareTo(StringBuilder other)` | Dictionary-order compare of contents (Java 11) | `sb.compareTo(new StringBuilder("abd"))` | `-1` |
| `boolean equals(Object o)` | NOT overridden: compares references | `sb.equals(new StringBuilder("abc"))` | `false` |
| `compare contents` | Use toString().equals or contentEquals | `sb.toString().equals(new StringBuilder("abc").toString())` | `true` |
| `String.contentEquals(builder)` | Compare a String with a builder | `"abc".contentEquals(sb)` | `true` |
| `int hashCode()` | Identity hash, so builders are poor HashMap keys | `sb.hashCode() == new StringBuilder("abc").hashCode()` | `false` |
| `String.join / String.valueOf(builder)` | Builder → String in other ways | `String.valueOf(sb) + "!"` | `"abc!"` |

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
