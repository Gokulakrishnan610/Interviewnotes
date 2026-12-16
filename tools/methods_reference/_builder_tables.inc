## Constructors and capacity

@table
@setup StringBuilder sb = new StringBuilder("Java");
new StringBuilder() ;; Empty, starting capacity 16 ;; new StringBuilder().capacity()
new StringBuilder(int capacity) ;; Empty, with the capacity you choose ;; new StringBuilder(100).capacity()
new StringBuilder(String s) ;; Starts with s; capacity = 16 + s.length() ;; new StringBuilder("Java").capacity()
new StringBuilder(CharSequence cs) ;; Copy any CharSequence ;; new StringBuilder(new StringBuilder("copy")).toString()
int length() ;; Number of chars stored now ;; sb.length()
int capacity() ;; Room before it must grow ;; sb.capacity()
+ capacity growth ;; When full it grows to (old * 2) + 2 ;; StringBuilder g = new StringBuilder(); g.append("x".repeat(17)); ;; g.capacity()
void ensureCapacity(int min) ;; Grow now if capacity < min ;; StringBuilder e = new StringBuilder(); e.ensureCapacity(50); ;; e.capacity()
void trimToSize() ;; Shrink capacity to the length ;; StringBuilder t = new StringBuilder(100); t.append("abc"); t.trimToSize(); ;; t.capacity()
void setLength(int n) ;; Cut to n chars, or pad with '\0' ;; StringBuilder c = new StringBuilder("Hello"); c.setLength(2); ;; c
+ setLength(0) ;; Fast way to clear and reuse a builder ;; StringBuilder z = new StringBuilder("old"); z.setLength(0); ;; z.length()
boolean isEmpty() ;; length() == 0 (Java 15) ;; new StringBuilder().isEmpty()
@end

## Adding text: append and insert

`append` and `insert` return the **same builder**, so calls can be chained.

@table
@setup StringBuilder sb = new StringBuilder("Java");
append(String s) ;; Add to the end ;; sb.append(" 23"); ;; sb
+ append(char c) ;; Add one char ;; StringBuilder a = new StringBuilder("ab"); a.append('c'); ;; a
+ append(int / long / double / float / boolean) ;; Numbers and booleans are added as text ;; StringBuilder a = new StringBuilder(); a.append(1).append(2.5).append(true).append(7L); ;; a
+ append(char[] str) ;; Add all chars of an array ;; StringBuilder a = new StringBuilder(); a.append(new char[] {'h', 'i'}); ;; a
+ append(char[] str, int offset, int len) ;; Add part of a char array ;; StringBuilder a = new StringBuilder(); a.append(new char[] {'a', 'b', 'c', 'd'}, 1, 2); ;; a
+ append(CharSequence s, int start, int end) ;; Add part of another string ;; StringBuilder a = new StringBuilder(); a.append("Hello", 1, 4); ;; a
+ append(Object o) ;; Adds o.toString() ;; StringBuilder a = new StringBuilder(); a.append(List.of(1, 2)); ;; a
+ append(null String) ;; null is added as the text "null" ;; StringBuilder a = new StringBuilder("x"); a.append((String) null); ;; a
+ append(StringBuilder / StringBuffer) ;; Add another builder's content ;; StringBuilder a = new StringBuilder("A"); a.append(new StringBuilder("B")); ;; a
appendCodePoint(int cp) ;; Add a char from its Unicode number ;; StringBuilder a = new StringBuilder(); a.appendCodePoint(65).appendCodePoint(9731); ;; a
repeat(CharSequence cs, int count) ;; Append cs count times (Java 21) ;; StringBuilder a = new StringBuilder("<"); a.repeat("=-", 3); ;; a
+ repeat(int codePoint, int count) ;; Append one char count times (Java 21) ;; StringBuilder a = new StringBuilder(); a.repeat('*', 5); ;; a
insert(int offset, String s) ;; Put text at a position (shifts the rest right) ;; StringBuilder i = new StringBuilder("Jva"); i.insert(1, "a"); ;; i
+ insert(int offset, char / int / boolean / double ...) ;; Any value, inserted as text ;; StringBuilder i = new StringBuilder("ab"); i.insert(1, 42).insert(0, true); ;; i
+ insert(0, x) ;; Insert at the front (prepend) ;; StringBuilder i = new StringBuilder("World"); i.insert(0, "Hello "); ;; i
+ insert(int index, char[] str, int offset, int len) ;; Part of a char array ;; StringBuilder i = new StringBuilder("[]"); i.insert(1, new char[] {'x', 'y', 'z'}, 0, 2); ;; i
+ insert(int dstOffset, CharSequence s, int start, int end) ;; Part of another string ;; StringBuilder i = new StringBuilder("--"); i.insert(1, "abcdef", 2, 4); ;; i
+ insert past length ;; Offset > length throws ;; StringBuilder i = new StringBuilder("ab"); i.insert(5, "x"); ;; i
@end

## Removing and changing

@table
@setup StringBuilder sb = new StringBuilder("Hello World");
delete(int start, int end) ;; Remove chars start..end-1 ;; StringBuilder d = new StringBuilder("Hello World"); d.delete(5, 11); ;; d
+ delete(start, big end) ;; end larger than length is allowed (clamped) ;; StringBuilder d = new StringBuilder("Hello"); d.delete(2, 100); ;; d
deleteCharAt(int index) ;; Remove one char ;; StringBuilder d = new StringBuilder("Hello"); d.deleteCharAt(1); ;; d
+ deleteCharAt(length() - 1) ;; Remove the last char (common in backtracking) ;; StringBuilder d = new StringBuilder("a,b,"); d.deleteCharAt(d.length() - 1); ;; d
replace(int start, int end, String s) ;; Replace chars start..end-1 with s (lengths may differ) ;; StringBuilder r = new StringBuilder("Hello World"); r.replace(6, 11, "Java"); ;; r
reverse() ;; Reverse the content in place ;; StringBuilder r = new StringBuilder("abc"); r.reverse(); ;; r
+ reverse() with emoji ;; Surrogate pairs stay correct ;; StringBuilder r = new StringBuilder("a😀"); r.reverse(); ;; r
setCharAt(int index, char c) ;; Change one char ;; StringBuilder r = new StringBuilder("cat"); r.setCharAt(0, 'b'); ;; r
@end

## Reading and searching

@table
@setup StringBuilder sb = new StringBuilder("banana");
char charAt(int index) ;; Char at index ;; sb.charAt(2)
int indexOf(String s) ;; First position of s, -1 if absent ;; sb.indexOf("an")
+ indexOf(String s, int from) ;; Search from a position ;; sb.indexOf("an", 2)
int lastIndexOf(String s) ;; Last position ;; sb.lastIndexOf("an")
+ lastIndexOf(String s, int from) ;; Backwards from a position ;; sb.lastIndexOf("an", 2)
String substring(int start) ;; Copy from start to end, as a String ;; sb.substring(3)
+ substring(int start, int end) ;; Copy start..end-1 ;; sb.substring(1, 4)
CharSequence subSequence(int start, int end) ;; Same as substring ;; sb.subSequence(0, 3)
void getChars(int srcBegin, int srcEnd, char[] dst, int dstBegin) ;; Copy chars into an array ;; char[] dst = new char[3]; sb.getChars(0, 3, dst, 0); ;; dst
IntStream chars() ;; Stream of chars ;; sb.chars().filter(c -> c == 'a').count()
IntStream codePoints() ;; Stream of code points ;; sb.codePoints().count()
int codePointAt(int index) ;; Unicode value at index ;; sb.codePointAt(0)
int codePointBefore(int index) ;; Unicode value before index ;; sb.codePointBefore(1)
int codePointCount(int begin, int end) ;; Real characters in a range ;; sb.codePointCount(0, sb.length())
int offsetByCodePoints(int index, int offset) ;; Index offset code points away ;; sb.offsetByCodePoints(0, 2)
@end

## Converting and comparing

@table
@setup StringBuilder sb = new StringBuilder("abc");
String toString() ;; The final String (a copy) ;; sb.toString()
int compareTo(StringBuilder other) ;; Dictionary-order compare of contents (Java 11) ;; sb.compareTo(new StringBuilder("abd"))
boolean equals(Object o) ;; NOT overridden: compares references ;; sb.equals(new StringBuilder("abc"))
+ compare contents ;; Use toString().equals or contentEquals ;; sb.toString().equals(new StringBuilder("abc").toString())
+ String.contentEquals(builder) ;; Compare a String with a builder ;; "abc".contentEquals(sb)
int hashCode() ;; Identity hash, so builders are poor HashMap keys ;; sb.hashCode() == new StringBuilder("abc").hashCode()
String.join / String.valueOf(builder) ;; Builder → String in other ways ;; String.valueOf(sb) + "!"
@end
