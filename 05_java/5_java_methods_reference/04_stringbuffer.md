# 04 – StringBuffer: Every Method

`StringBuffer` has **exactly the same methods** as [StringBuilder](03_stringbuilder.md). The only difference: every method is `synchronized`, so one object can be shared safely by many threads, at the cost of speed. It is older (Java 1.0); `StringBuilder` came in Java 5 as the faster single-thread version.

```java
StringBuffer sbf = new StringBuffer("Hi");
sbf.append(" there").insert(0, ">> ").reverse();
```

## String vs StringBuilder vs StringBuffer

| | `String` | `StringBuilder` | `StringBuffer` |
|---|---|---|---|
| Mutable? | No | Yes | Yes |
| Thread-safe? | Yes (immutable) | No | Yes (synchronized methods) |
| Speed | Slow for repeated changes | Fastest | Slower than StringBuilder (locking) |
| Since | 1.0 | 5 | 1.0 |
| `equals` compares | contents | references | references |
| Use when | text does not change | building text in one thread (almost always) | building text shared between threads (rare) |

Every result below came from running the example on Java 23 with `StringBuffer`.

## Constructors and capacity

Each row below starts from this setup:

```java
StringBuffer sb = new StringBuffer("Java");
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `new StringBuffer()` | Empty, starting capacity 16 | `new StringBuffer().capacity()` | `16` |
| `new StringBuffer(int capacity)` | Empty, with the capacity you choose | `new StringBuffer(100).capacity()` | `100` |
| `new StringBuffer(String s)` | Starts with s; capacity = 16 + s.length() | `new StringBuffer("Java").capacity()` | `20` |
| `new StringBuffer(CharSequence cs)` | Copy any CharSequence | `new StringBuffer(new StringBuffer("copy")).toString()` | `"copy"` |
| `int length()` | Number of chars stored now | `sb.length()` | `4` |
| `int capacity()` | Room before it must grow | `sb.capacity()` | `20` |
| `capacity growth` | When full it grows to (old * 2) + 2 | `StringBuffer g = new StringBuffer(); g.append("x".repeat(17));` | `g.capacity() = 34` |
| `void ensureCapacity(int min)` | Grow now if capacity < min | `StringBuffer e = new StringBuffer(); e.ensureCapacity(50);` | `e.capacity() = 50` |
| `void trimToSize()` | Shrink capacity to the length | `StringBuffer t = new StringBuffer(100); t.append("abc"); t.trimToSize();` | `t.capacity() = 3` |
| `void setLength(int n)` | Cut to n chars, or pad with '\0' | `StringBuffer c = new StringBuffer("Hello"); c.setLength(2);` | `c = "He"` |
| `setLength(0)` | Fast way to clear and reuse a builder | `StringBuffer z = new StringBuffer("old"); z.setLength(0);` | `z.length() = 0` |
| `boolean isEmpty()` | length() == 0 (Java 15) | `new StringBuffer().isEmpty()` | `true` |

## Adding text: append and insert

`append` and `insert` return the **same builder**, so calls can be chained.

Each row below starts from this setup:

```java
StringBuffer sb = new StringBuffer("Java");
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `append(String s)` | Add to the end | `sb.append(" 23");` | `sb = "Java 23"` |
| `append(char c)` | Add one char | `StringBuffer a = new StringBuffer("ab"); a.append('c');` | `a = "abc"` |
| `append(int / long / double / float / boolean)` | Numbers and booleans are added as text | `StringBuffer a = new StringBuffer(); a.append(1).append(2.5).append(true).append(7L);` | `a = "12.5true7"` |
| `append(char[] str)` | Add all chars of an array | `StringBuffer a = new StringBuffer(); a.append(new char[] {'h', 'i'});` | `a = "hi"` |
| `append(char[] str, int offset, int len)` | Add part of a char array | `StringBuffer a = new StringBuffer(); a.append(new char[] {'a', 'b', 'c', 'd'}, 1, 2);` | `a = "bc"` |
| `append(CharSequence s, int start, int end)` | Add part of another string | `StringBuffer a = new StringBuffer(); a.append("Hello", 1, 4);` | `a = "ell"` |
| `append(Object o)` | Adds o.toString() | `StringBuffer a = new StringBuffer(); a.append(List.of(1, 2));` | `a = "[1, 2]"` |
| `append(null String)` | null is added as the text "null" | `StringBuffer a = new StringBuffer("x"); a.append((String) null);` | `a = "xnull"` |
| `append(StringBuffer / StringBuffer)` | Add another builder's content | `StringBuffer a = new StringBuffer("A"); a.append(new StringBuffer("B"));` | `a = "AB"` |
| `appendCodePoint(int cp)` | Add a char from its Unicode number | `StringBuffer a = new StringBuffer(); a.appendCodePoint(65).appendCodePoint(9731);` | `a = "A☃"` |
| `repeat(CharSequence cs, int count)` | Append cs count times (Java 21) | `StringBuffer a = new StringBuffer("<"); a.repeat("=-", 3);` | `a = "<=-=-=-"` |
| `repeat(int codePoint, int count)` | Append one char count times (Java 21) | `StringBuffer a = new StringBuffer(); a.repeat('*', 5);` | `a = "*****"` |
| `insert(int offset, String s)` | Put text at a position (shifts the rest right) | `StringBuffer i = new StringBuffer("Jva"); i.insert(1, "a");` | `i = "Java"` |
| `insert(int offset, char / int / boolean / double ...)` | Any value, inserted as text | `StringBuffer i = new StringBuffer("ab"); i.insert(1, 42).insert(0, true);` | `i = "truea42b"` |
| `insert(0, x)` | Insert at the front (prepend) | `StringBuffer i = new StringBuffer("World"); i.insert(0, "Hello ");` | `i = "Hello World"` |
| `insert(int index, char[] str, int offset, int len)` | Part of a char array | `StringBuffer i = new StringBuffer("[]"); i.insert(1, new char[] {'x', 'y', 'z'}, 0, 2);` | `i = "[xy]"` |
| `insert(int dstOffset, CharSequence s, int start, int end)` | Part of another string | `StringBuffer i = new StringBuffer("--"); i.insert(1, "abcdef", 2, 4);` | `i = "-cd-"` |
| `insert past length` | Offset > length throws | `StringBuffer i = new StringBuffer("ab"); i.insert(5, "x");` | `throws StringIndexOutOfBoundsException` |

## Removing and changing

Each row below starts from this setup:

```java
StringBuffer sb = new StringBuffer("Hello World");
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `delete(int start, int end)` | Remove chars start..end-1 | `StringBuffer d = new StringBuffer("Hello World"); d.delete(5, 11);` | `d = "Hello"` |
| `delete(start, big end)` | end larger than length is allowed (clamped) | `StringBuffer d = new StringBuffer("Hello"); d.delete(2, 100);` | `d = "He"` |
| `deleteCharAt(int index)` | Remove one char | `StringBuffer d = new StringBuffer("Hello"); d.deleteCharAt(1);` | `d = "Hllo"` |
| `deleteCharAt(length() - 1)` | Remove the last char (common in backtracking) | `StringBuffer d = new StringBuffer("a,b,"); d.deleteCharAt(d.length() - 1);` | `d = "a,b"` |
| `replace(int start, int end, String s)` | Replace chars start..end-1 with s (lengths may differ) | `StringBuffer r = new StringBuffer("Hello World"); r.replace(6, 11, "Java");` | `r = "Hello Java"` |
| `reverse()` | Reverse the content in place | `StringBuffer r = new StringBuffer("abc"); r.reverse();` | `r = "cba"` |
| `reverse() with emoji` | Surrogate pairs stay correct | `StringBuffer r = new StringBuffer("a😀"); r.reverse();` | `r = "😀a"` |
| `setCharAt(int index, char c)` | Change one char | `StringBuffer r = new StringBuffer("cat"); r.setCharAt(0, 'b');` | `r = "bat"` |

## Reading and searching

Each row below starts from this setup:

```java
StringBuffer sb = new StringBuffer("banana");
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
StringBuffer sb = new StringBuffer("abc");
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `String toString()` | The final String (a copy) | `sb.toString()` | `"abc"` |
| `int compareTo(StringBuffer other)` | Dictionary-order compare of contents (Java 11) | `sb.compareTo(new StringBuffer("abd"))` | `-1` |
| `boolean equals(Object o)` | NOT overridden: compares references | `sb.equals(new StringBuffer("abc"))` | `false` |
| `compare contents` | Use toString().equals or contentEquals | `sb.toString().equals(new StringBuffer("abc").toString())` | `true` |
| `String.contentEquals(builder)` | Compare a String with a builder | `"abc".contentEquals(sb)` | `true` |
| `int hashCode()` | Identity hash, so builders are poor HashMap keys | `sb.hashCode() == new StringBuffer("abc").hashCode()` | `false` |
| `String.join / String.valueOf(builder)` | Builder → String in other ways | `String.valueOf(sb) + "!"` | `"abc!"` |

## Thread-safety demo

```java
public class BufferThreads {
    public static void main(String[] args) throws InterruptedException {
        StringBuffer safe = new StringBuffer();
        StringBuilder unsafe = new StringBuilder();
        Runnable job = () -> {
            for (int i = 0; i < 10_000; i++) {
                safe.append('x');
                unsafe.append('x');
            }
        };
        Thread t1 = new Thread(job), t2 = new Thread(job);
        t1.start(); t2.start();
        t1.join(); t2.join();
        System.out.println("StringBuffer length  = " + safe.length());
        System.out.println("StringBuilder length = " + unsafe.length() + " (may be less, or the threads may even throw)");
    }
}
```

Typical output (the second number changes from run to run):

```plaintext
StringBuffer length  = 20000
StringBuilder length = 17342 (may be less, or the threads may even throw)
```

## Interview points
- Same API as StringBuilder; only the `synchronized` keyword differs.
- In real code prefer `StringBuilder`; text is almost never built by two threads at once.
- Neither overrides `equals`; both implement `Comparable` (Java 11), so `compareTo` compares contents.
- Both are `final` classes and extend `AbstractStringBuilder`.
