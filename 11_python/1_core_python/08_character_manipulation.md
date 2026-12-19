# 08 – Character Manipulation

Python has **no char type**: a character is a string of length 1. To do arithmetic on letters, convert them to numbers with `ord()` and back with `chr()`.

| Character | `ord()` | Character | `ord()` |
|---|---|---|---|
| `'0'` | 48 | `'9'` | 57 |
| `'A'` | 65 | `'Z'` | 90 |
| `'a'` | 97 | `'z'` | 122 |
| `' '` | 32 | | |

**Useful facts:** `ord('a') - ord('A') == 32`. A letter's position in the alphabet is `ord(c) - ord('a')` (a = 0 … z = 25). A digit's value is `ord(c) - ord('0')`, or just `int(c)`.

## Checking a character

```python
for ch in "aZ5 #":
    print(repr(ch), ch.isalpha(), ch.isupper(), ch.islower(), ch.isdigit(), ch.isalnum(), ch.isspace())
```

Output:

```text
'a' True False True False True False
'Z' True True False False True False
'5' False False False True True False
' ' False False False False False True
'#' False False False False False False
```

The same checks by hand (useful when the question forbids built-ins): `'a' <= ch <= 'z'`, `'A' <= ch <= 'Z'`, `'0' <= ch <= '9'`.

## Converting case without upper()/lower()

```python
s = "Hello World 2026"
out = ""
for ch in s:
    if 'a' <= ch <= 'z':
        out += chr(ord(ch) - 32)       # small → capital
    elif 'A' <= ch <= 'Z':
        out += chr(ord(ch) + 32)       # capital → small
    else:
        out += ch
print(out)
print(s.swapcase())                    # the built-in way
```

Output:

```text
hELLO wORLD 2026
hELLO wORLD 2026
```

## Shifting letters with wrap-around (Caesar cipher)
Move each letter k places forward; after `z` comes `a` again. The trick: turn the letter into 0–25, add k, take `% 26`, turn it back.

```mermaid
flowchart LR
    A["'y'"] -->|"ord − ord('a')"| B["24"] -->|"+ 3"| C["27"] -->|"% 26"| D["1"] -->|"chr(1 + ord('a'))"| E["'b'"]
```

```python
s = input().strip()
k = 3
out = []
for ch in s:
    if ch.islower():
        out.append(chr((ord(ch) - ord('a') + k) % 26 + ord('a')))
    elif ch.isupper():
        out.append(chr((ord(ch) - ord('A') + k) % 26 + ord('A')))
    else:
        out.append(ch)            # keep spaces and symbols
print("".join(out))
```

Input:

```input
Zoho xyz!
```

Output:

```text
Crkr abc!
```

To **decode**, shift by `-k` (Python's `%` handles negatives correctly: `-1 % 26 == 25`).

## Counting kinds of characters

```python
s = input()
vowels = consonants = digits = spaces = others = 0
for ch in s:
    if ch.isalpha():
        if ch.lower() in "aeiou":
            vowels += 1
        else:
            consonants += 1
    elif ch.isdigit():
        digits += 1
    elif ch == " ":
        spaces += 1
    else:
        others += 1
print(vowels, consonants, digits, spaces, others)
```

Input:

```input
Zoho Corp 2026!
```

Output:

```text
3 5 4 2 1
```

## Letter frequency with a 26-slot list
A fixed list of 26 counters is faster than a dict and keeps the letters in order.

```python
s = "programming"
count = [0] * 26
for ch in s:
    count[ord(ch) - ord('a')] += 1
for i in range(26):
    if count[i] > 0:
        print(chr(i + ord('a')) + str(count[i]), end=" ")
print()
```

Output:

```text
a1 g2 i1 m2 n1 o1 p1 r2
```

## Digit characters ↔ numbers

```python
s = "4096"
total = 0
for ch in s:
    total = total * 10 + (ord(ch) - ord('0'))   # build the number digit by digit
print(total + 1, int(s) + 1)
print(str(7) + "7", chr(ord('0') + 7))
```

Output:

```text
4097 4097
77 7
```

## Try yourself
1. Toggle the case of every letter in a string without `swapcase()`.
2. Print the alphabet position of each letter of a word: `abc` → `1 2 3`.
3. Shift each letter by its own position: `abc` → `ace` (`a`+0, `b`+1, `c`+2).
4. Check whether a string is a pangram using the 26-slot list.
