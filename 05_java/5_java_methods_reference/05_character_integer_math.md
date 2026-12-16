# 05 – Character, Integer (wrappers) and Math: Every Method

These three classes come up in almost every string and number problem: checking whether a char is a digit, converting `"101"` to an int, finding `max`, `abs`, `pow`. Every result below came from running the example on Java 23.

## 1. Character: checking a char

Each row below starts from this setup:

```java
char c = 'a';
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `static boolean isLetter(char c)` | A letter (any language) | `Character.isLetter('é')` | `true` |
| `static boolean isDigit(char c)` | A digit 0-9 (and other scripts' digits) | `Character.isDigit('7')` | `true` |
| `static boolean isLetterOrDigit(char c)` | Letter or digit (alphanumeric check) | `Character.isLetterOrDigit('_')` | `false` |
| `static boolean isAlphabetic(int cp)` | Alphabetic (slightly wider than isLetter) | `Character.isAlphabetic('Z')` | `true` |
| `static boolean isUpperCase(char c)` | Capital letter | `Character.isUpperCase('Q')` | `true` |
| `static boolean isLowerCase(char c)` | Small letter | `Character.isLowerCase('Q')` | `false` |
| `static boolean isTitleCase(char c)` | Title-case letter (rare, e.g. 'ǅ') | `Character.isTitleCase('ǅ')` | `true` |
| `static boolean isWhitespace(char c)` | Space, tab, newline, ... | `Character.isWhitespace('\t')` | `true` |
| `static boolean isSpaceChar(char c)` | Unicode space separator (no tab) | `Character.isSpaceChar('\t')` | `false` |
| `static boolean isSpace(char c)` | Old (deprecated) ASCII whitespace check | `Character.isSpace(' ')` | `true` |
| `static boolean isISOControl(char c)` | Control character such as '\n' | `Character.isISOControl('\n')` | `true` |
| `static boolean isDefined(char c)` | Has a meaning in Unicode | `Character.isDefined('A')` | `true` |
| `static boolean isJavaIdentifierStart(char c)` | Can start a Java variable name | `Character.isJavaIdentifierStart('$')` | `true` |
| `static boolean isJavaIdentifierPart(char c)` | Can appear in a Java variable name | `Character.isJavaIdentifierPart('9')` | `true` |
| `static boolean isJavaLetter / isJavaLetterOrDigit` | Old (deprecated) names of the two above | `Character.isJavaLetter('_')` | `true` |
| `static boolean isUnicodeIdentifierStart / Part(int cp)` | Identifier rules from the Unicode standard | `Character.isUnicodeIdentifierStart('a') + " " + Character.isUnicodeIdentifierPart('-')` | `"true false"` |
| `static boolean isIdentifierIgnorable(char c)` | Ignorable inside identifiers (control chars) | `Character.isIdentifierIgnorable('\u0000')` | `true` |
| `static boolean isIdeographic(int cp)` | CJK ideograph | `Character.isIdeographic('中')` | `true` |
| `static boolean isMirrored(char c)` | Mirrored in right-to-left text, like brackets | `Character.isMirrored('(')` | `true` |
| `static boolean isEmoji(int cp)` | Emoji (Java 21); also isEmojiPresentation, isEmojiModifier, isEmojiModifierBase, isEmojiComponent, isExtendedPictographic | `Character.isEmoji("😀".codePointAt(0))` | `true` |
| `isEmojiPresentation / isEmojiModifier / isEmojiModifierBase / isEmojiComponent / isExtendedPictographic` | The other Java 21 emoji checks | `Character.isEmojiPresentation(0x1F600) + " " + Character.isEmojiModifier(0x1F3FB) + " " + Character.isEmojiModifierBase(0x1F44D) + " " + Character.isEmojiComponent('#') + " " + Character.isExtendedPictographic(0x1F600)` | `"true true true true true"` |

## 2. Character: converting

Each row below starts from this setup:

```java
char c = 'a';
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `static char toUpperCase(char c)` | To capital | `Character.toUpperCase(c)` | `'A'` |
| `static char toLowerCase(char c)` | To small | `Character.toLowerCase('M')` | `'m'` |
| `static char toTitleCase(char c)` | To title case | `Character.toTitleCase('a')` | `'A'` |
| `static int getNumericValue(char c)` | Value of a digit (letters a-z give 10-35) | `Character.getNumericValue('7') + " " + Character.getNumericValue('z')` | `"7 35"` |
| `static int digit(char c, int radix)` | Value of a digit in a base, -1 if not a digit | `Character.digit('f', 16)` | `15` |
| `static char forDigit(int d, int radix)` | Digit value → char | `Character.forDigit(11, 16)` | `'b'` |
| `c - '0'` | Most used: digit char → int | `'8' - '0'` | `8` |
| `(char) (c + 1)` | Next letter | `(char) (c + 1)` | `'b'` |
| `c - 'a'` | Letter → 0..25 index (for int[26] counting) | `'d' - 'a'` | `3` |
| `(int) c` | char → its Unicode / ASCII number | `(int) 'A'` | `65` |
| `static String toString(char c)` | char → String | `Character.toString('x')` | `"x"` |
| `toString(int codePoint)` | Code point → String | `Character.toString(128512)` | `"😀"` |
| `static Character valueOf(char c)` | Boxed Character (cached for 0-127) | `Character.valueOf('a') == Character.valueOf('a')` | `true` |
| `char charValue()` | Unbox | `Character.valueOf('k').charValue()` | `'k'` |
| `static int compare(char x, char y)` | x - y | `Character.compare('a', 'c')` | `-2` |
| `int compareTo(Character other)` | Same, as an instance method | `Character.valueOf('b').compareTo('a')` | `1` |
| `static int hashCode(char c)` | The char's number | `Character.hashCode('A')` | `65` |
| `static char reverseBytes(char c)` | Swap the two bytes | `(int) Character.reverseBytes('Ă')` | `513` |
| `static String getName(int cp)` | Official Unicode name | `Character.getName('A')` | `"LATIN CAPITAL LETTER A"` |
| `static int codePointOf(String name)` | Name → code point | `Character.codePointOf("LATIN SMALL LETTER A")` | `97` |
| `static int getType(char c)` | Unicode category number | `Character.getType('A') == Character.UPPERCASE_LETTER` | `true` |
| `static byte getDirectionality(char c)` | Left-to-right / right-to-left class | `Character.getDirectionality('A') == Character.DIRECTIONALITY_LEFT_TO_RIGHT` | `true` |
| `Optional describeConstable()` | Constant API (rare) | `Character.valueOf('q').describeConstable().isPresent()` | `true` |

## 3. Character: code points and surrogates (emoji and rare scripts)

A Java `char` is 16 bits. Characters beyond U+FFFF (most emoji) need **two** chars, a *surrogate pair*.

Each row below starts from this setup:

```java
String e = "😀";
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `static int charCount(int cp)` | 1 or 2 chars needed | `Character.charCount(e.codePointAt(0))` | `2` |
| `static char[] toChars(int cp)` | Code point → char(s) | `Character.toChars(65)` | `[A]` |
| `static int toCodePoint(char high, char low)` | Pair → code point | `Character.toCodePoint(e.charAt(0), e.charAt(1))` | `128512` |
| `static char highSurrogate / lowSurrogate(int cp)` | Split a code point into the pair | `(int) Character.highSurrogate(128512) + " " + (int) Character.lowSurrogate(128512)` | `"55357 56832"` |
| `static boolean isSurrogate / isHighSurrogate / isLowSurrogate(char c)` | Is it half of a pair? | `Character.isSurrogate(e.charAt(0)) + " " + Character.isHighSurrogate(e.charAt(0)) + " " + Character.isLowSurrogate(e.charAt(1))` | `"true true true"` |
| `static boolean isSurrogatePair(char hi, char lo)` | Do the two chars form a pair? | `Character.isSurrogatePair(e.charAt(0), e.charAt(1))` | `true` |
| `static boolean isBmpCodePoint / isSupplementaryCodePoint / isValidCodePoint(int cp)` | Fits in 1 char / needs 2 / is a legal code point | `Character.isBmpCodePoint(65) + " " + Character.isSupplementaryCodePoint(128512) + " " + Character.isValidCodePoint(-1)` | `"true true false"` |
| `static int codePointAt / codePointBefore(CharSequence s, int i)` | Code point at / before an index | `Character.codePointAt(e, 0) + " " + Character.codePointBefore("ab", 1)` | `"128512 97"` |
| `static int codePointCount(CharSequence s, int b, int e)` | Real characters in a range | `Character.codePointCount("a" + e, 0, 3)` | `2` |
| `static int offsetByCodePoints(CharSequence s, int i, int n)` | Index n code points later | `Character.offsetByCodePoints("a" + e + "b", 0, 2)` | `3` |

## 4. Integer (and the other wrappers)

`Integer` wraps an `int`. `Long`, `Short`, `Byte`, `Double`, `Float` have the same kind of methods (`parseLong`, `Double.parseDouble`, `Long.MAX_VALUE`, ...).

Each row below starts from this setup:

```java
Integer x = 42;
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `static int parseInt(String s)` | String → int | `Integer.parseInt("-123")` | `-123` |
| `parseInt(String s, int radix)` | From another base | `Integer.parseInt("ff", 16)` | `255` |
| `parseInt(CharSequence s, int begin, int end, int radix)` | Parse part of a string (Java 9) | `Integer.parseInt("ab123cd", 2, 5, 10)` | `123` |
| `static Integer valueOf(String / int)` | Boxed Integer (cached for -128..127) | `Integer.valueOf("77")` | `77` |
| `valueOf cache` | Same object inside the cache range... | `Integer.valueOf(127) == Integer.valueOf(127)` | `true` |
| `valueOf cache` | ...different objects outside it: use equals! | `Integer.valueOf(128) == Integer.valueOf(128)` | `false` |
| `static Integer decode(String s)` | Understands 0x, #, 0 prefixes | `Integer.decode("0x1F") + " " + Integer.decode("010")` | `"31 8"` |
| `static String toString(int i)` | int → String | `Integer.toString(255)` | `"255"` |
| `toString(int i, int radix)` | In any base | `Integer.toString(255, 2)` | `"11111111"` |
| `static String toBinaryString / toOctalString / toHexString(int i)` | Base 2 / 8 / 16 text | `Integer.toBinaryString(10) + " " + Integer.toOctalString(10) + " " + Integer.toHexString(255)` | `"1010 12 ff"` |
| `toBinaryString(negative)` | Negative numbers show all 32 bits (two's complement) | `Integer.toBinaryString(-1)` | `"11111111111111111111111111111111"` |
| `static int MAX_VALUE / MIN_VALUE` | Limits of int | `Integer.MAX_VALUE + " " + Integer.MIN_VALUE` | `"2147483647 -2147483648"` |
| `overflow` | MAX_VALUE + 1 wraps around silently | `Integer.MAX_VALUE + 1` | `-2147483648` |
| `static int compare(int a, int b)` | -1, 0, 1 safely (no overflow, unlike a - b) | `Integer.compare(5, 9)` | `-1` |
| `int compareTo(Integer other)` | Instance version | `x.compareTo(40)` | `1` |
| `boolean equals(Object o)` | Same value and both Integer | `x.equals(42)` | `true` |
| `equals(Long)` | Different wrapper type → false | `x.equals(42L)` | `false` |
| `static int max / min / sum(int a, int b)` | Handy as method references (Integer::sum) | `Integer.max(3, 8) + Integer.min(3, 8) + Integer.sum(3, 8)` | `22` |
| `static int signum(int i)` | -1, 0 or 1 | `Integer.signum(-50)` | `-1` |
| `static int bitCount(int i)` | Number of 1 bits | `Integer.bitCount(7)` | `3` |
| `static int highestOneBit / lowestOneBit(int i)` | Keep only the top / bottom 1 bit | `Integer.highestOneBit(100) + " " + Integer.lowestOneBit(100)` | `"64 4"` |
| `static int numberOfLeadingZeros / numberOfTrailingZeros(int i)` | Zeros before the first / after the last 1 bit | `Integer.numberOfLeadingZeros(1) + " " + Integer.numberOfTrailingZeros(8)` | `"31 3"` |
| `static int reverse(int i)` | Reverse the bit order | `Integer.reverse(1)` | `-2147483648` |
| `static int reverseBytes(int i)` | Reverse the byte order | `Integer.toHexString(Integer.reverseBytes(0x01020304))` | `"4030201"` |
| `static int rotateLeft / rotateRight(int i, int d)` | Circular bit shift | `Integer.rotateLeft(1, 3) + " " + Integer.rotateRight(1, 1)` | `"8 -2147483648"` |
| `static int compress / expand(int i, int mask)` | Gather / scatter bits by a mask (Java 19) | `Integer.compress(0b1010, 0b1010) + " " + Integer.expand(0b11, 0b1010)` | `"3 10"` |
| `static int parseUnsignedInt / toUnsignedString / toUnsignedLong` | Treat the 32 bits as unsigned | `Integer.toUnsignedString(-1) + " " + Integer.toUnsignedLong(-1)` | `"4294967295 4294967295"` |
| `static int compareUnsigned / divideUnsigned / remainderUnsigned` | Unsigned arithmetic | `Integer.compareUnsigned(-1, 1) + " " + Integer.divideUnsigned(-1, 2) + " " + Integer.remainderUnsigned(-1, 10)` | `"1 2147483647 5"` |
| `parseUnsignedInt(String)` | Text above MAX_VALUE fits as unsigned | `Integer.parseUnsignedInt("4294967295")` | `-1` |
| `static int hashCode(int i)` | The value itself | `Integer.hashCode(99)` | `99` |
| `static Integer getInteger(String prop)` | Reads a system property as an int (rare) | `Integer.getInteger("no.such.property", 5)` | `5` |
| `intValue / longValue / doubleValue / floatValue / shortValue / byteValue` | Unbox to a primitive type | `x.doubleValue() + " " + x.byteValue()` | `"42.0 42"` |
| `describeConstable / resolveConstantDesc` | Constant API (rare) | `x.describeConstable()` | `Optional[42]` |

## 5. Math

Each row below starts from this setup:

```java
double d = 7.6;
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `static int abs(int a) (also long, float, double)` | Absolute value | `Math.abs(-9)` | `9` |
| `abs(Integer.MIN_VALUE)` | Trap: has no positive version, stays negative | `Math.abs(Integer.MIN_VALUE)` | `-2147483648` |
| `static int absExact(int a)` | abs that throws on overflow (Java 15) | `Math.absExact(Integer.MIN_VALUE)` | `throws ArithmeticException` |
| `static max / min` | Larger / smaller of two | `Math.max(4, 11) + " " + Math.min(4, 11)` | `"11 4"` |
| `static double pow(double a, double b)` | a to the power b (returns double) | `Math.pow(2, 10)` | `1024.0` |
| `static double sqrt(double a)` | Square root | `Math.sqrt(144)` | `12.0` |
| `static double cbrt(double a)` | Cube root | `Math.cbrt(27)` | `3.0` |
| `static double hypot(double x, double y)` | sqrt(x² + y²) without overflow | `Math.hypot(3, 4)` | `5.0` |
| `static double ceil(double a)` | Round up | `Math.ceil(d)` | `8.0` |
| `static double floor(double a)` | Round down | `Math.floor(d)` | `7.0` |
| `static long round(double a)` | Nearest whole number (.5 goes up); returns long (int for float) | `Math.round(2.5) + " " + Math.round(-2.5)` | `"3 -2"` |
| `static double rint(double a)` | Nearest, .5 goes to the even number | `Math.rint(2.5) + " " + Math.rint(3.5)` | `"2.0 4.0"` |
| `static int floorDiv(int a, int b)` | Division rounding down (differs from / for negatives) | `Math.floorDiv(-7, 2) + " vs " + (-7 / 2)` | `"-4 vs -3"` |
| `static int floorMod(int a, int b)` | Modulo that is never negative for positive b | `Math.floorMod(-7, 3) + " vs " + (-7 % 3)` | `"2 vs -1"` |
| `static int ceilDiv / ceilMod(int a, int b)` | Division rounding up (Java 18): pages = ceilDiv(items, perPage) | `Math.ceilDiv(7, 2) + " " + Math.ceilMod(7, 2)` | `"4 -1"` |
| `static int floorDivExact / ceilDivExact` | Same, but throw on overflow (Java 18) | `Math.floorDivExact(Integer.MIN_VALUE, -1)` | `throws ArithmeticException` |
| `static int addExact / subtractExact / multiplyExact / divideExact(int a, int b)` | Throw ArithmeticException on overflow | `Math.addExact(Integer.MAX_VALUE, 1)` | `throws ArithmeticException` |
| `multiplyExact` | No overflow → normal result | `Math.multiplyExact(1000, 1000)` | `1000000` |
| `static int incrementExact / decrementExact / negateExact` | ++, --, - with overflow check | `Math.incrementExact(5) + " " + Math.decrementExact(5) + " " + Math.negateExact(5)` | `"6 4 -5"` |
| `static int toIntExact(long v)` | long → int, throws if it doesn't fit | `Math.toIntExact(3_000_000_000L)` | `throws ArithmeticException` |
| `divideExact` | The only overflowing division: MIN_VALUE / -1 | `Math.divideExact(Integer.MIN_VALUE, -1)` | `throws ArithmeticException` |
| `static long multiplyFull(int a, int b)` | int × int as an exact long | `Math.multiplyFull(100_000, 100_000)` | `10000000000L` |
| `static long multiplyHigh / unsignedMultiplyHigh(long a, long b)` | Upper 64 bits of a 128-bit product | `Math.multiplyHigh(Long.MAX_VALUE, 4)` | `1L` |
| `static int clamp(long v, int min, int max)` | Keep v inside [min, max] (Java 21) | `Math.clamp(150, 0, 100) + " " + Math.clamp(-5, 0, 100)` | `"100 0"` |
| `static double signum(double d)` | -1.0, 0.0 or 1.0 | `Math.signum(-3.2)` | `-1.0` |
| `static double copySign(double mag, double sign)` | mag with the sign of sign | `Math.copySign(5.0, -1.0)` | `-5.0` |
| `static double random()` | 0.0 <= r < 1.0 | `Math.random() < 1.0` | `true` |
| `random int in [lo, hi]` | (int) (Math.random() * (hi - lo + 1)) + lo | `int r = (int) (Math.random() * 6) + 1;` | `r >= 1 && r <= 6 = true` |
| `static double log(double a)` | Natural log (base e) | `Math.log(Math.E)` | `1.0` |
| `static double log10(double a)` | Base-10 log | `Math.log10(1000)` | `3.0` |
| `log base 2` | log(x) / log(2) | `Math.log(8) / Math.log(2)` | `3.0` |
| `static double log1p / expm1(double x)` | log(1+x) and e^x - 1, accurate for tiny x | `Math.log1p(0) + " " + Math.expm1(0)` | `"0.0 0.0"` |
| `static double exp(double a)` | e to the power a | `Math.exp(1)` | `2.7182818284590455` |
| `static double sin / cos / tan(double rad)` | Trigonometry, angle in radians | `Math.sin(Math.PI / 2) + " " + Math.cos(0) + " " + Math.round(Math.tan(Math.PI / 4))` | `"1.0 1.0 1"` |
| `static double asin / acos / atan / atan2` | Inverse trig | `Math.toDegrees(Math.atan2(1, 1))` | `45.0` |
| `static double sinh / cosh / tanh` | Hyperbolic functions | `Math.sinh(0) + Math.cosh(0) + Math.tanh(0)` | `1.0` |
| `static double toRadians / toDegrees` | Convert angle units | `Math.toDegrees(Math.PI)` | `180.0` |
| `static double fma(double a, double b, double c)` | a*b + c with one rounding | `Math.fma(2.0, 3.0, 4.0)` | `10.0` |
| `static double ulp / nextUp / nextDown / nextAfter` | Floating-point neighbours (rare) | `Math.nextUp(1.0) > 1.0` | `true` |
| `static int getExponent / scalb / IEEEremainder` | Floating-point internals (rare) | `Math.getExponent(8.0) + " " + Math.scalb(1.0, 3) + " " + Math.IEEEremainder(10, 3)` | `"3 8.0 1.0"` |
| `static double PI / E` | Constants | `Math.PI` | `3.141592653589793` |

## 6. Autoboxing in one picture

```java
int a = 5;
Integer b = a;          // autoboxing: Integer.valueOf(5)
int c = b;              // unboxing: b.intValue()
Integer n = null;
int boom = n;           // NullPointerException while unboxing!
List<Integer> list = new ArrayList<>(List.of(10, 20, 30));
list.remove(1);                    // removes INDEX 1 → [10, 30]
list.remove(Integer.valueOf(10));  // removes the VALUE 10 → [30]
```

## 7. Interview traps
- `Integer a = 128, b = 128; a == b` is `false` (outside the -128..127 cache). Always compare wrappers with `equals`.
- `Math.round(-2.5)` is `-2` (rounds towards positive infinity at .5); `Math.round` returns `long` for double input.
- `-7 / 2 == -3` and `-7 % 2 == -1` in Java (truncation towards zero). Use `Math.floorMod` for a non-negative remainder.
- `Math.abs(Integer.MIN_VALUE)` is still negative.
- `Integer.MAX_VALUE + 1` silently overflows; use `long` or `Math.addExact`.
- Comparator `(a, b) -> a - b` can overflow for large values; use `Integer.compare(a, b)`.
- `Character.isDigit` accepts digits from other scripts; for ASCII only, check `c >= '0' && c <= '9'`.
