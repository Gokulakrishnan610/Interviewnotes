# 16 – Zoho-Style Problems in Python

Zoho's programming rounds (round 1 on paper or a system, round 2 "advanced programming") ask **array, string, matrix and pattern** problems more than heavy algorithms. They check that the output format is exact. Each problem below reads input the exam way and was run to produce the output shown.

**Approach in the exam:** read the input → solve with the simplest correct loops → print exactly the format asked → then improve if time remains.

## 1. Sort odd positions descending, even positions ascending

```python
a = list(map(int, input().split()))
even = sorted(a[0::2])                 # indexes 0, 2, 4, ...
odd = sorted(a[1::2], reverse=True)    # indexes 1, 3, 5, ...
a[0::2], a[1::2] = even, odd           # slice assignment puts them back
print(*a)
```

Input:

```input
13 2 4 15 12 10 5
```

Output:

```text
4 15 5 10 12 2 13
```

## 2. Number to words (Indian system up to crores)

```python
ones = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten",
        "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
tens = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]

def two(n):                     # 0..99
    return ones[n] if n < 20 else (tens[n // 10] + (" " + ones[n % 10] if n % 10 else ""))

def three(n):                   # 0..999
    words = []
    if n >= 100:
        words.append(ones[n // 100] + " hundred")
    if n % 100:
        words.append(two(n % 100))
    return " ".join(words)

def to_words(n):
    if n == 0:
        return "zero"
    parts = []
    for size, name in ((10 ** 7, "crore"), (10 ** 5, "lakh"), (1000, "thousand")):
        if n >= size:
            parts.append(three(n // size) + " " + name)
            n %= size
    if n:
        parts.append(three(n))
    return " ".join(parts)

print(to_words(int(input())))
```

Input:

```input
12345678
```

Output:

```text
one crore twenty three lakh forty five thousand six hundred seventy eight
```

## 3. Sum of the numbers hidden in a string

```python
s = input().strip()
total, num = 0, ""
for ch in s + " ":                    # the extra space flushes the last number
    if ch.isdigit():
        num += ch
    else:
        if num:
            total += int(num)
        num = ""
print(total)
```

Input:

```input
ab12cd3e45f
```

Output:

```text
60
```

## 4. Remove the characters of the second string from the first

```python
a = input().strip()
b = set(input().strip())
print("".join(ch for ch in a if ch not in b))
```

Input:

```input
zohocorporation
oat
```

Output:

```text
zhcrprin
```

## 5. Roman ↔ integer

```python
values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}

def roman_to_int(s):
    total = 0
    for i in range(len(s)):
        if i + 1 < len(s) and values[s[i]] < values[s[i + 1]]:
            total -= values[s[i]]       # IV, IX, XL ...: subtract the smaller one
        else:
            total += values[s[i]]
    return total

def int_to_roman(n):
    table = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"),
             (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
    out = ""
    for v, sym in table:
        while n >= v:
            out += sym
            n -= v
    return out

s = input().strip()
print(roman_to_int(s), int_to_roman(roman_to_int(s)))
```

Input:

```input
MCMXCIV
```

Output:

```text
1994 MCMXCIV
```

## 6. Next bigger number with the same digits

```python
d = list(input().strip())
i = len(d) - 2
while i >= 0 and d[i] >= d[i + 1]:    # find the first digit that is smaller than its right neighbour
    i -= 1
if i < 0:
    print("not possible")
else:
    j = len(d) - 1
    while d[j] <= d[i]:               # smallest digit on the right that is bigger than d[i]
        j -= 1
    d[i], d[j] = d[j], d[i]
    d[i + 1:] = reversed(d[i + 1:])   # the smallest arrangement of the rest
    print("".join(d))
```

Input:

```input
218765
```

Output:

```text
251678
```

## 7. Excel column title ↔ number

```python
def to_number(title):
    n = 0
    for ch in title:
        n = n * 26 + (ord(ch) - ord("A") + 1)
    return n

def to_title(n):
    out = ""
    while n > 0:
        n, r = divmod(n - 1, 26)          # -1 because there is no "zero" letter
        out = chr(ord("A") + r) + out
    return out

print(to_number("AB"), to_number("ZY"), to_title(28), to_title(701), to_title(52))
```

Output:

```text
28 701 AB ZY AZ
```

## 8. Rearrange as max, min, second max, second min ...

```python
a = sorted(map(int, input().split()))
l, r = 0, len(a) - 1
out = []
while l <= r:
    out.append(a[r]); r -= 1
    if l <= r:
        out.append(a[l]); l += 1
print(*out)
```

Input:

```input
1 2 3 4 5 6 7
```

Output:

```text
7 1 6 2 5 3 4
```

## 9. Validate an IPv4 address

```python
def valid_ip(s):
    parts = s.split(".")
    if len(parts) != 4:
        return False
    for p in parts:
        if not p.isdigit() or (len(p) > 1 and p[0] == "0") or int(p) > 255:
            return False
    return True

for s in ["192.168.1.1", "256.1.1.1", "1.2.3", "01.2.3.4", "a.b.c.d"]:
    print(s, valid_ip(s))
```

Output:

```text
192.168.1.1 True
256.1.1.1 False
1.2.3 False
01.2.3.4 False
a.b.c.d False
```

## 10. Word frequency, highest first, ties alphabetical

```python
words = input().lower().split()
freq = {}
for w in words:
    freq[w] = freq.get(w, 0) + 1
for w in sorted(freq, key=lambda w: (-freq[w], w)):
    print(w, freq[w])
```

Input:

```input
the cat and the dog and the bird
```

Output:

```text
the 3
and 2
bird 1
cat 1
dog 1
```

## 11. Merge two sorted lists without duplicates

```python
a = list(map(int, input().split()))
b = list(map(int, input().split()))
i = j = 0
out = []
while i < len(a) or j < len(b):
    if j == len(b) or (i < len(a) and a[i] <= b[j]):
        x = a[i]; i += 1
    else:
        x = b[j]; j += 1
    if not out or out[-1] != x:
        out.append(x)
print(*out)
```

Input:

```input
1 2 2 5 9
2 3 5 10
```

Output:

```text
1 2 3 5 9 10
```

## 12. Print a word as a pyramid of its prefixes, centred

```python
s = input().strip()
n = len(s)
for i in range(1, n + 1):
    print(" " * (n - i) + " ".join(s[:i]))
```

Input:

```input
ZOHO
```

Output:

```text
   Z
  Z O
 Z O H
Z O H O
```

## 13. Matrix: sum of each "ring" (outer border, then inner ones)

```python
n = int(input())
g = [list(map(int, input().split())) for _ in range(n)]
rings = []
for k in range((n + 1) // 2):
    s = 0
    for r in range(k, n - k):
        for c in range(k, n - k):
            if r in (k, n - 1 - k) or c in (k, n - 1 - k):
                s += g[r][c]
    rings.append(s)
print(*rings)
```

Input:

```input
4
1 2 3 4
5 6 7 8
9 10 11 12
13 14 15 16
```

Output:

```text
102 34
```

## 14. Shortest palindrome by adding characters in front (the p.py problem)

Your own approach: try adding the last 1, 2, 3, ... characters, reversed, to the front, and stop at the first palindrome. It works; the same idea, written more simply:

```python
s = input().strip()
for k in range(len(s)):
    candidate = s[len(s) - k:][::-1] + s   # the last k characters, reversed, in front
    if candidate == candidate[::-1]:
        print(candidate)
        break
```

Input:

```input
aacecaaa
```

Output:

```text
aaacecaaa
```

O(n²). The O(n) way uses the KMP prefix function on `s + "#" + s[::-1]`; mention it if asked to optimise.

## 15. Running XOR: find the number that appears an odd number of times (the xor.py problem)

```python
n = int(input())
x = 0
for _ in range(n):
    x ^= int(input())          # pairs cancel: a ^ a = 0
print(x)
```

Input:

```input
7
4
3
4
4
4
5
3
```

Output:

```text
5
```

## 16. Spiral, diamond and X patterns
These are on the [2D lists page](../1_core_python/16_2d_lists_matrix.md) (spiral fill) and the [patterns page](../1_core_python/11_star_patterns.md) (diamond, word in X shape).

## Round 3 (advanced / system design) preview
Zoho's later rounds often ask you to **build a small application** in 1–2 hours: a railway reservation system, a taxi booking system, a library or a bank. Use classes, lists and dicts, keep the menu simple, and handle wrong input. See [OOP in Python](../1_core_python/27_oop.md) (the library mini project) and the [Python interview questions](../3_python_interview/README.md).
