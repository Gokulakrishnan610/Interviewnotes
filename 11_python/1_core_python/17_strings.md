# 17 – Strings: How They Work

A string (`str`) is an **ordered, immutable sequence of characters**. Single, double and triple quotes all make strings: `'a'`, `"zoho"`, `"""many lines"""`. There is no separate char type: `"a"` is a string of length 1.

## Indexing and slicing (the same as lists)

```steps
p y t h o n :: s[0]=0 s[-1]=5 :: `s[0]` is 'p', `s[-1]` is 'n'.
p y t h o n :: start=1 stop=4 :: `s[1:4]` is "yth": indexes 1, 2, 3 :: win=1..3
p y t h o n :: :: `s[::-1]` walks from the end: "nohtyp" :: o=0..5
```

```python
s = "python"
print(s[0], s[-1], s[1:4], s[:2], s[2:], s[::-1], s[::2])
print(len(s), "th" in s, s.find("th"))
```

Output:

```text
p n yth py thon nohtyp pto
6 True 2
```

## Strings are immutable
You can't change a character in place. Every "change" makes a **new string**.

```python
s = "zoho"
try:
    s[0] = "Z"
except TypeError as e:
    print("error:", e)
s = "Z" + s[1:]            # build a new string instead
print(s)
chars = list("zoho")       # or: turn into a list, change, join back
chars[0] = "Z"
print("".join(chars))
```

Output:

```text
error: 'str' object does not support item assignment
Zoho
Zoho
```

**Why immutable?** Strings can be dict keys and set items (their hash never changes), they are safe to share, and Python can reuse the same object for equal literals.

## Building strings efficiently
`s += "x"` in a loop creates a new string each time. For long loops, collect pieces in a **list** and `"".join` them once.

```python
parts = []
for i in range(5):
    parts.append(str(i))
print("".join(parts), "-".join(parts))
print("ab" * 3, "=" * 10)
```

Output:

```text
01234 0-1-2-3-4
ababab ==========
```

## Escape characters and raw strings

| Escape | Meaning |
|---|---|
| `\n` | New line |
| `\t` | Tab |
| `\\` | A backslash |
| `\'` `\"` | Quotes inside quotes |

```python
print("line1\nline2\ttabbed")
print('It\'s', "a \"quote\"")
print(r"C:\new\test")          # raw string: backslashes are kept as they are
print(len("\n"), len(r"\n"))
```

Output:

```text
line1
line2	tabbed
It's a "quote"
C:\new\test
1 2
```

## Comparing strings
`==` compares content. `<` and `>` compare **character by character using Unicode codes**, so all capitals come before all small letters.

```python
print("apple" < "banana", "apple" < "Apple", "Zebra" < "apple")
print("app" < "apple", "10" < "9")        # "10" < "9": compares '1' with '9'
print(sorted(["banana", "Apple", "cherry"]))
print(sorted(["banana", "Apple", "cherry"], key=str.lower))
```

Output:

```text
True False True
True True
['Apple', 'banana', 'cherry']
['Apple', 'banana', 'cherry']
```

## f-strings: the way to format output

```python
name, marks, rank = "GK", 92.456, 3
print(f"{name} scored {marks:.1f} and is rank {rank}")
print(f"|{name:<6}|{name:>6}|{name:^6}|")
print(f"{rank:03d} {1234567:,} {0.25:.0%} {255:b}")
print(f"{marks=}")
```

Output:

```text
GK scored 92.5 and is rank 3
|GK    |    GK|  GK  |
003 1,234,567 25% 11111111
marks=92.456
```

## Looping over a string

```python
s = "zoho"
for ch in s:
    print(ch, end=" ")
print()
for i, ch in enumerate(s):
    print(f"{i}{ch}", end=" ")
print()
for i in range(len(s) - 1, -1, -1):
    print(s[i], end="")
print()
```

Output:

```text
z o h o
0z 1o 2h 3o
ohoz
```

## String ↔ list ↔ number

```python
s = "4 8 15"
nums = list(map(int, s.split()))       # "4 8 15" → [4, 8, 15]
print(nums, sum(nums))
print(" ".join(map(str, nums)))         # back to "4 8 15"
word = "hello"
print(list(word), "".join(sorted(word)), "".join(reversed(word)))
print(int("007") + 1, str(3.0), "5" + str(5), int("5") + 5)
```

Output:

```text
[4, 8, 15] 27
4 8 15
['h', 'e', 'l', 'l', 'o'] ehllo olleh
8 3.0 55 10
```

## Time complexity

| Operation | Time |
|---|---|
| `s[i]`, `len(s)` | O(1) |
| `s[a:b]` | O(b − a) |
| `x in s`, `find`, `count`, `replace` | O(n) |
| `s + t` | O(len(s) + len(t)) |
| `"".join(parts)` | O(total length) |
| `s += c` in a loop of n | up to O(n²) |

## Try yourself
1. Count the words in a sentence that has extra spaces between words.
2. Print each word of a sentence with its length: `zoho 4`.
3. Check whether two strings are rotations of each other. *(Hint: `b in a + a`.)*

Next: **[String: every method](18_string_methods.md)**.
