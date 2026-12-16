# 02 – String: Every Method

`String` is an **immutable** sequence of characters (`final class String implements CharSequence, Comparable<String>`). No method changes the string it is called on; every "change" returns a **new** string. Forgetting to store the result (`s.toUpperCase();` alone) is the number-one String bug.

Every result below was produced by running the example on Java 23. Strings in the Result column are shown in quotes so you can see spaces.

## 1. Creating strings

```java
String a = "hello";                         // literal: goes to the String pool
String b = new String("hello");             // new object on the heap (a != b)
String c = new String(new char[] {'h', 'i'});          // from char[]
String d = new String(new char[] {'a', 'b', 'c', 'd'}, 1, 2);  // "bc" (offset, count)
String e = new String(bytes, StandardCharsets.UTF_8); // from byte[]
String f = new String(new StringBuilder("sb"));       // from StringBuilder
String g = String.valueOf(42);              // "42"
String h = """
    text block (Java 15+)
    keeps line breaks
    """;
```

Each row below starts from this setup:

```java
String s = "Hello World";
String a = "hello";
String b = new String("hello");
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `"literal" == "literal"` | Same literal → same pooled object | `a == "hello"` | `true` |
| `new String(..) == literal` | new always makes a new object | `a == b` | `false` |
| `equals` | Compare contents: always use this | `a.equals(b)` | `true` |
| `intern()` | Returns the pooled copy of the string | `b.intern() == a` | `true` |
| `new String(char[], offset, count)` | Part of a char array | `new String(new char[] {'a', 'b', 'c', 'd'}, 1, 2)` | `"bc"` |
| `new String(byte[], Charset)` | Decode bytes | `new String(new byte[] {72, 105}, java.nio.charset.StandardCharsets.UTF_8)` | `"Hi"` |

## 2. Length, emptiness and single characters

Each row below starts from this setup:

```java
String s = "Hello World";
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `int length()` | Number of chars | `s.length()` | `11` |
| `boolean isEmpty()` | true only when length() == 0 | `"".isEmpty()` | `true` |
| `isEmpty()` | Spaces are not empty | `"  ".isEmpty()` | `false` |
| `boolean isBlank()` | Empty or only whitespace (Java 11) | `"  \t".isBlank()` | `true` |
| `char charAt(int index)` | Char at index (0-based) | `s.charAt(4)` | `'o'` |
| `charAt(int index)` | Bad index throws | `s.charAt(20)` | `throws StringIndexOutOfBoundsException` |
| `char[] toCharArray()` | Copy of the chars as an array | `"abc".toCharArray()` | `[a, b, c]` |
| `void getChars(int srcBegin, int srcEnd, char[] dst, int dstBegin)` | Copy a range of chars into an existing array | `char[] dst = new char[5]; s.getChars(0, 5, dst, 0);` | `dst = [H, e, l, l, o]` |
| `IntStream chars()` | Stream of char values (as ints) | `s.chars().filter(ch -> ch == 'o').count()` | `2L` |
| `IntStream codePoints()` | Stream of Unicode code points (handles emoji) | `"a😀".codePoints().count()` | `2L` |
| `int codePointAt(int index)` | Unicode value at index | `"A".codePointAt(0)` | `65` |
| `int codePointBefore(int index)` | Unicode value just before index | `"AB".codePointBefore(2)` | `66` |
| `int codePointCount(int begin, int end)` | Number of real characters in a range | `"a😀".codePointCount(0, "a😀".length())` | `2` |
| `length() with emoji` | An emoji outside the basic plane takes 2 chars | `"a😀".length()` | `3` |
| `int offsetByCodePoints(int index, int offset)` | Index that is offset code points away | `"a😀b".offsetByCodePoints(0, 2)` | `3` |

## 3. Comparing

Each row below starts from this setup:

```java
String s = "Hello World";
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `boolean equals(Object o)` | Same characters, case-sensitive | `"Java".equals("java")` | `false` |
| `boolean equalsIgnoreCase(String t)` | Ignore upper/lower case | `"Java".equalsIgnoreCase("JAVA")` | `true` |
| `boolean contentEquals(CharSequence cs)` | Compare with a StringBuilder/StringBuffer | `"abc".contentEquals(new StringBuilder("abc"))` | `true` |
| `int compareTo(String t)` | Dictionary order: negative, 0, positive (difference of first differing chars) | `"apple".compareTo("banana")` | `-1` |
| `compareTo` | If one is a prefix, the difference of lengths | `"app".compareTo("apple")` | `-2` |
| `compareTo` | Uppercase letters come before lowercase | `"Z".compareTo("a")` | `-7` |
| `int compareToIgnoreCase(String t)` | Order ignoring case | `"Z".compareToIgnoreCase("a")` | `25` |
| `boolean regionMatches(int off, String other, int ooff, int len)` | Compare parts of two strings | `s.regionMatches(6, "World!", 0, 5)` | `true` |
| `regionMatches(boolean ignoreCase, ...)` | Same, optionally ignoring case | `s.regionMatches(true, 6, "WORLD", 0, 5)` | `true` |
| `int hashCode()` | s[0]*31^(n-1) + ... + s[n-1]; cached after first call | `"ab".hashCode()` | `3105` |

## 4. Searching

Each row below starts from this setup:

```java
String s = "Hello World";
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `boolean contains(CharSequence t)` | Is t somewhere inside? | `s.contains("lo W")` | `true` |
| `boolean startsWith(String prefix)` | Starts with | `s.startsWith("Hell")` | `true` |
| `startsWith(String prefix, int offset)` | Starts with, checking from offset | `s.startsWith("World", 6)` | `true` |
| `boolean endsWith(String suffix)` | Ends with | `s.endsWith("ld")` | `true` |
| `int indexOf(int ch)` | First index of a char, -1 if absent | `s.indexOf('o')` | `4` |
| `indexOf(int ch, int fromIndex)` | Search from an index | `s.indexOf('o', 5)` | `7` |
| `indexOf(String str)` | First index of a substring | `s.indexOf("World")` | `6` |
| `indexOf(String str, int fromIndex)` | Substring, from an index | `s.indexOf("l", 4)` | `9` |
| `indexOf(int ch, int begin, int end)` | Search only inside begin..end-1 (Java 21) | `s.indexOf('o', 0, 4)` | `-1` |
| `indexOf(String str, int begin, int end)` | Substring inside a range (Java 21) | `s.indexOf("lo", 0, 5)` | `3` |
| `indexOf (absent)` | Not found | `s.indexOf('z')` | `-1` |
| `int lastIndexOf(int ch)` | Last index of a char | `s.lastIndexOf('o')` | `7` |
| `lastIndexOf(int ch, int fromIndex)` | Search backwards from an index | `s.lastIndexOf('o', 6)` | `4` |
| `lastIndexOf(String str)` | Last index of a substring | `s.lastIndexOf("l")` | `9` |
| `lastIndexOf(String str, int fromIndex)` | Substring, backwards from an index | `s.lastIndexOf("l", 5)` | `3` |
| `boolean matches(String regex)` | Whole string matches the regex | `"abc123".matches("[a-z]+\\d+")` | `true` |
| `matches` | Must match the WHOLE string, not a part | `"abc123".matches("\\d+")` | `false` |

## 5. Extracting parts

Each row below starts from this setup:

```java
String s = "Hello World";
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `String substring(int begin)` | From begin to the end | `s.substring(6)` | `"World"` |
| `substring(int begin, int end)` | begin inclusive, end exclusive | `s.substring(0, 5)` | `"Hello"` |
| `substring(begin, end)` | begin > end or out of range throws | `s.substring(5, 2)` | `throws StringIndexOutOfBoundsException` |
| `CharSequence subSequence(int begin, int end)` | Same as substring, typed as CharSequence | `s.subSequence(0, 4)` | `"Hell"` |
| `String[] split(String regex)` | Split around matches of a regex | `"a,b,,c,,".split(",")` | `[a, b, , c]` |
| `split` | Trailing empty strings are removed; middle ones stay | `"a,b,,c,,".split(",").length` | `4` |
| `split(String regex, int limit)` | limit > 0: at most limit pieces | `"a,b,c,d".split(",", 2)` | `[a, b,c,d]` |
| `split(regex, -1)` | Negative limit keeps trailing empties | `"a,b,,".split(",", -1)` | `[a, b, , ]` |
| `split on . or \|` | Special regex chars need escaping | `"1.2.3".split("\\.")` | `[1, 2, 3]` |
| `split on spaces` | One or more spaces | `"a  b   c".split("\\s+")` | `[a, b, c]` |
| `split("")` | Split into single characters | `"abc".split("")` | `[a, b, c]` |
| `String[] splitWithDelimiters(String regex, int limit)` | Split but keep the delimiters (Java 21) | `"a+b-c".splitWithDelimiters("[+-]", 0)` | `[a, +, b, -, c]` |
| `Stream<String> lines()` | Stream of lines (Java 11) | `"one\ntwo\nthree".lines().toList()` | `[one, two, three]` |

## 6. Changing (each returns a NEW string)

Each row below starts from this setup:

```java
String s = "Hello World";
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `String toUpperCase()` | All upper case | `s.toUpperCase()` | `"HELLO WORLD"` |
| `String toLowerCase()` | All lower case | `s.toLowerCase()` | `"hello world"` |
| `toUpperCase(Locale)` | With a locale (safe choice: Locale.ROOT) | `"title".toUpperCase(Locale.ROOT)` | `"TITLE"` |
| `immutability` | Calling without storing changes nothing | `s.toUpperCase();` | `s = "Hello World"` |
| `String concat(String t)` | Join two strings (same as +) | `s.concat("!")` | `"Hello World!"` |
| `String replace(char old, char new)` | Replace every char | `s.replace('l', 'L')` | `"HeLLo WorLd"` |
| `replace(CharSequence old, CharSequence new)` | Replace every substring (plain text, not regex) | `s.replace("World", "Java")` | `"Hello Java"` |
| `String replaceAll(String regex, String repl)` | Replace every regex match | `"a1b22c333".replaceAll("\\d+", "#")` | `"a#b#c#"` |
| `replaceAll` | Remove all non-letters | `"J@va 23!".replaceAll("[^a-zA-Z]", "")` | `"Jva"` |
| `replaceAll with groups` | $1, $2 refer to captured groups | `"2026-12-16".replaceAll("(\\d+)-(\\d+)-(\\d+)", "$3/$2/$1")` | `"16/12/2026"` |
| `String replaceFirst(String regex, String repl)` | Replace only the first match | `"a1b2c3".replaceFirst("\\d", "#")` | `"a#b2c3"` |
| `String trim()` | Remove leading/trailing chars <= ' ' (old, ASCII only) | `"  hi  ".trim()` | `"hi"` |
| `String strip()` | Remove leading/trailing Unicode whitespace (Java 11) | `"\u2003hi\u2003".strip()` | `"hi"` |
| `trim vs strip` | trim does NOT remove the Unicode em-space | `"\u2003hi\u2003".trim().length()` | `4` |
| `String stripLeading()` | Only the start | `"  hi  ".stripLeading()` | `"hi  "` |
| `String stripTrailing()` | Only the end | `"  hi  ".stripTrailing()` | `"  hi"` |
| `String repeat(int count)` | Repeat the string (Java 11) | `"ab".repeat(3)` | `"ababab"` |
| `String indent(int n)` | Add n spaces to each line (negative removes); adds a final \n (Java 12) | `"a\nb".indent(2)` | `"  a ⏎   b ⏎ "` |
| `String stripIndent()` | Remove common leading spaces from every line (Java 15) | `"   a\n     b".stripIndent()` | `"a ⏎   b"` |
| `String translateEscapes()` | Turn the text \n, \t into real escapes (Java 15) | `"a\\tb".length() + " chars -> " + "a\\tb".translateEscapes().length() + " chars"` | `"4 chars -> 3 chars"` |
| `<R> R transform(Function<String, R> f)` | Apply a function to the string (Java 12) | `"42".transform(Integer::parseInt) + 1` | `43` |
| `String intern()` | Pooled copy (see section 1) | `new String("x").intern() == "x"` | `true` |
| `String toString()` | Returns the string itself | `s.toString() == s` | `true` |

## 7. Static methods: joining, formatting, converting

Each row below starts from this setup:

```java
List<String> list = List.of("a", "b", "c");
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `static String join(CharSequence sep, CharSequence... parts)` | Join with a separator | `String.join("-", "x", "y", "z")` | `"x-y-z"` |
| `join(CharSequence sep, Iterable parts)` | Join a list | `String.join(", ", list)` | `"a, b, c"` |
| `static String format(String fmt, Object... args)` | printf-style text | `String.format("%s is %d years", "Ravi", 21)` | `"Ravi is 21 years"` |
| `format %.2f` | 2 decimal places | `String.format("%.2f", 3.14159)` | `"3.14"` |
| `format %5d / %-5s` | Width: right / left aligned | `String.format("[%5d][%-5s]", 42, "ab")` | `"[   42][ab   ]"` |
| `format %05d` | Pad with zeros | `String.format("%05d", 42)` | `"00042"` |
| `format %x %o %b %c %e %%` | Hex, octal, boolean, char, scientific, percent sign | `String.format("%x %o %b %c %e %%", 255, 8, true, 'A', 12345.0)` | `"ff 10 true A 1.234500e+04 %"` |
| `format %,d` | Thousands separator | `String.format("%,d", 1234567)` | `"1,234,567"` |
| `String formatted(Object... args)` | Instance version of format (Java 15) | `"%d + %d".formatted(2, 3)` | `"2 + 3"` |
| `static String valueOf(x)` | Any value to String (int, long, double, char, boolean, char[], Object) | `String.valueOf(3.5)` | `"3.5"` |
| `valueOf(Object null)` | A null object gives the text "null" (no exception) | `String.valueOf((Object) null)` | `"null"` |
| `valueOf(char[])` | chars to String | `String.valueOf(new char[] {'o', 'k'})` | `"ok"` |
| `valueOf(char[], offset, count)` | Part of a char array | `String.valueOf(new char[] {'a', 'b', 'c'}, 1, 2)` | `"bc"` |
| `static String copyValueOf(char[] data)` | Same as valueOf(char[]) | `String.copyValueOf(new char[] {'h', 'i'})` | `"hi"` |
| `byte[] getBytes()` | Encode to bytes (default charset UTF-8) | `"Hi".getBytes()` | `[72, 105]` |
| `getBytes(Charset)` | Encode with a given charset | `"é".getBytes(java.nio.charset.StandardCharsets.UTF_8).length` | `2` |
| `Optional<String> describeConstable()` | Optional holding this string (constant API, rarely used) | `"k".describeConstable()` | `Optional[k]` |
| `String resolveConstantDesc(Lookup)` | Returns itself (constant API, rarely used) | `"k".resolveConstantDesc(java.lang.invoke.MethodHandles.lookup())` | `"k"` |

## 8. Converting to and from other types

Each row below starts from this setup:

```java
String n = "123";
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `Integer.parseInt(String)` | String → int | `Integer.parseInt(n) + 1` | `124` |
| `Integer.parseInt(bad)` | Not a number | `Integer.parseInt("12a")` | `throws NumberFormatException` |
| `Integer.valueOf(String)` | String → Integer object | `Integer.valueOf(n)` | `123` |
| `Double.parseDouble(String)` | String → double | `Double.parseDouble("2.5")` | `2.5` |
| `Boolean.parseBoolean(String)` | "true" (any case) → true, everything else false | `Boolean.parseBoolean("TRUE")` | `true` |
| `Integer.toString(int) / "" + x` | int → String | `Integer.toString(7) + "" + 8` | `"78"` |
| `Integer.parseInt(s, radix)` | Binary/hex text → int | `Integer.parseInt("1010", 2)` | `10` |
| `String.valueOf(char) / Character.toString` | char → String | `Character.toString('z')` | `"z"` |
| `s.charAt(i) - '0'` | Digit char → int value | `'7' - '0'` | `7` |
| `(char) ('a' + 2)` | int → letter | `(char) ('a' + 2)` | `'c'` |
| `new StringBuilder(s).reverse().toString()` | Reverse a String | `new StringBuilder("abc").reverse().toString()` | `"cba"` |

## 9. String pool and immutability in a picture

```mermaid
flowchart LR
    subgraph Heap
        subgraph Pool[String pool]
            H["hello"]
        end
        N["hello (new object)"]
    end
    a[a = literal hello] --> H
    c[c = literal hello] --> H
    b[b = new String hello] --> N
```

- `a == c` is `true` (same pooled object), `a == b` is `false`, `a.equals(b)` is `true`.
- Strings are immutable so that they are safe to share in the pool, safe as `HashMap` keys (hash is cached), and thread-safe.
- In a loop, `s += x` creates a new String every time (O(n²) overall). Use `StringBuilder` (next page).

## 10. Practice program

```java
import java.util.*;

public class StringPractice {
    public static void main(String[] args) {
        String text = "  Java is fun and Java is fast  ";

        String clean = text.strip();
        System.out.println("[" + clean + "]");
        System.out.println("words = " + clean.split("\\s+").length);
        System.out.println("first Java = " + clean.indexOf("Java") + ", last = " + clean.lastIndexOf("Java"));

        // count each word
        Map<String, Integer> count = new TreeMap<>();
        for (String w : clean.toLowerCase().split("\\s+")) count.merge(w, 1, Integer::sum);
        System.out.println(count);

        // palindrome check ignoring case and non-letters
        String p = "Madam, I'm Adam";
        String only = p.replaceAll("[^A-Za-z]", "").toLowerCase();
        System.out.println(only + " palindrome? " + new StringBuilder(only).reverse().toString().equals(only));

        // capitalise each word
        StringBuilder title = new StringBuilder();
        for (String w : "hello big world".split(" ")) {
            title.append(Character.toUpperCase(w.charAt(0))).append(w.substring(1)).append(' ');
        }
        System.out.println(title.toString().strip());

        // anagram check
        char[] x = "listen".toCharArray(), y = "silent".toCharArray();
        Arrays.sort(x);
        Arrays.sort(y);
        System.out.println("anagram? " + Arrays.equals(x, y));

        // character frequency with an int[26]
        int[] freq = new int[26];
        for (char ch : "banana".toCharArray()) freq[ch - 'a']++;
        System.out.println("a=" + freq[0] + " b=" + freq[1] + " n=" + freq['n' - 'a']);
    }
}
```

Output:

```text
[Java is fun and Java is fast]
words = 7
first Java = 0, last = 16
{and=1, fast=1, fun=1, is=2, java=2}
madamimadam palindrome? true
Hello Big World
anagram? true
a=3 b=1 n=2
```

## 11. Interview traps
- `==` vs `equals`: `==` compares references. Always compare text with `equals` (or `"literal".equals(x)` to be null-safe).
- `s.toUpperCase();` alone does nothing: strings are immutable, store the result.
- `split(".")` returns an empty array because `.` is a regex meaning "any char". Use `split("\\.")`.
- `substring(begin, end)`: `end` is exclusive, so length of the result is `end - begin`.
- `trim()` vs `strip()`: `strip()` understands Unicode whitespace.
- `isEmpty()` vs `isBlank()`: `"  "` is not empty but is blank.
- `String.valueOf(null object)` gives `"null"`, but `obj.toString()` on null throws `NullPointerException`.
- `"a" + 1 + 2` is `"a12"`, but `1 + 2 + "a"` is `"3a"` (left to right).
- `length()` for String, `length` for arrays, `size()` for collections.
