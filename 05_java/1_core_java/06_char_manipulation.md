# 06 – Character Manipulation

## 1. The main idea: a `char` is a number
Every character has a code, so you can add, subtract and compare characters.

| Characters | Codes | Remember |
|---|---|---|
| `'0'` to `'9'` | 48 to 57 | `'0'` = 48 |
| `'A'` to `'Z'` | 65 to 90 | `'A'` = 65 |
| `'a'` to `'z'` | 97 to 122 | `'a'` = 97 |
| space | 32 | Also the gap between `'a'` and `'A'` |

```java
public class CharBasics {
    public static void main(String[] args) {
        char c = 'A';
        System.out.println(c + 1);            // char + int = int
        System.out.println((char) (c + 1));   // cast back to char
        System.out.println((int) 'a');
        c++;                                  // ++ keeps it a char
        System.out.println(c);
        c += 2;                               // += also keeps it a char
        System.out.println(c);
        System.out.println('A' + 'B');        // 65 + 66
        System.out.println("" + 'A' + 'B');   // String first, so it joins
    }
}
```

Output:

```text
66
B
97
B
D
131
AB
```

**Trap:** `char d = c + 1;` does not compile, because `c + 1` is an `int`. Write `(char) (c + 1)`.

## 2. The formulas you must know

| Need | Formula | Example |
|---|---|---|
| Digit char → number | `c - '0'` | `'7' - '0'` = 7 |
| Number → digit char | `(char) (n + '0')` | 7 → `'7'` |
| Letter → position 0–25 | `c - 'a'` | `'d' - 'a'` = 3 |
| Position → letter | `(char) (p + 'a')` | 3 → `'d'` |
| Upper → lower | `(char) (c + 32)` | `'A'` → `'a'` |
| Lower → upper | `(char) (c - 32)` | `'a'` → `'A'` |
| Is it a digit? | `c >= '0' && c <= '9'` | |
| Is it lowercase? | `c >= 'a' && c <= 'z'` | |

Built-in versions: `Character.isDigit(c)`, `isLetter(c)`, `isUpperCase(c)`, `toUpperCase(c)`. Interviewers often ask you **not** to use them, so know the formulas.

## 3. Wrapping around: after z comes a
Adding 3 to `'y'` should give `'b'`, but `'y' + 3` is `'|'`. Use `% 26`:

```
new letter = (c - 'a' + shift) % 26 + 'a'

'y' + 3:  ('y' - 'a' + 3) % 26 + 'a'
        = (24 + 3) % 26 + 'a'
        = 1 + 'a'
        = 'b'
```

Three steps: **go to 0–25 → shift and wrap with % 26 → come back to a letter.**

## Solved problem 1: Caesar cipher (shift each letter)

**Problem:** shift each letter of `"Xyz Abc!"` by 3. Leave other characters alone.

```java
public class Caesar {
    public static void main(String[] args) {
        String s = "Xyz Abc!";
        int shift = 3;
        String result = "";
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);             // character at index i
            if (c >= 'a' && c <= 'z') {
                c = (char) ((c - 'a' + shift) % 26 + 'a');
            } else if (c >= 'A' && c <= 'Z') {
                c = (char) ((c - 'A' + shift) % 26 + 'A');
            }
            result += c;
        }
        System.out.println(result);
    }
}
```

Output:

```text
Abc Def!
```

To decode, use `(c - 'a' - shift + 26) % 26 + 'a'`. The `+ 26` avoids a negative number.

## Solved problem 2: toggle case without built-in methods

```java
public class ToggleCase {
    public static void main(String[] args) {
        String s = "JaVa 23";
        String result = "";
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (c >= 'a' && c <= 'z') c = (char) (c - 32);
            else if (c >= 'A' && c <= 'Z') c = (char) (c + 32);
            result += c;
        }
        System.out.println(result);
    }
}
```

Output:

```text
jAvA 23
```

## Solved problem 3: convert the string "1234" to an int without parseInt

**Idea:** `number = number * 10 + digit`. Multiplying by 10 makes room for the next digit.

```
'1' → 0*10 + 1 = 1
'2' → 1*10 + 2 = 12
'3' → 12*10 + 3 = 123
'4' → 123*10 + 4 = 1234
```

```java
public class StringToInt {
    public static void main(String[] args) {
        String s = "1234";
        int num = 0;
        for (int i = 0; i < s.length(); i++) {
            num = num * 10 + (s.charAt(i) - '0');
        }
        System.out.println(num + 1);      // + 1 proves it is a number
    }
}
```

Output:

```text
1235
```

## Solved problem 4: expand "a3b2c1" to "aaabbc"

```java
public class Expand {
    public static void main(String[] args) {
        String s = "a3b2c1";
        for (int i = 0; i < s.length(); i += 2) {    // jump 2: letter, digit
            char letter = s.charAt(i);
            int times = s.charAt(i + 1) - '0';
            for (int j = 0; j < times; j++) {
                System.out.print(letter);
            }
        }
        System.out.println();
    }
}
```

Output:

```text
aaabbc
```

This works for single-digit counts. File 15 solves the version with counts like `a12`.

## Try yourself
1. Print all letters from `'a'` to `'z'` using a loop on `char`.
2. Find the sum of digits in `"a1b2c3"`. *(Answer: 6)*
3. Print the alphabet value sum of `"abc"` where a=1, b=2. *(Use `c - 'a' + 1`. Answer: 6)*
