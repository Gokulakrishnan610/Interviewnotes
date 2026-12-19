# 19 – String Problems

String questions are the most common in Zoho rounds 1 and 2. Each program below reads input the exam way and is checked against its output.

## 1. Palindrome, ignoring case and symbols

```python
s = input().strip()
clean = "".join(ch.lower() for ch in s if ch.isalnum())
print(clean, clean == clean[::-1])
```

Input:

```input
A man, a plan, a canal: Panama
```

Output:

```text
amanaplanacanalpanama True
```

## 2. Shortest palindrome by adding characters in front
Add the fewest characters to the **front** to make a palindrome. Take the longest palindrome that starts at index 0; the rest, reversed, goes in front.

```python
s = input().strip()
if s == s[::-1]:
    print(s)
else:
    for end in range(len(s), 0, -1):
        if s[:end] == s[:end][::-1]:          # longest palindromic prefix
            print(s[end:][::-1] + s)
            break
```

Input:

```input
abcd
```

Output:

```text
dcbabcd
```

## 3. Anagram check

```python
a = input().strip().lower()
b = input().strip().lower()
print("anagram" if sorted(a) == sorted(b) else "not anagram")
count = [0] * 26                 # O(n) way with a counter list
for ch in a:
    count[ord(ch) - 97] += 1
for ch in b:
    count[ord(ch) - 97] -= 1
print(all(c == 0 for c in count))
```

Input:

```input
Listen
Silent
```

Output:

```text
anagram
True
```

## 4. Compress: aaabbc → a3b2c1

```python
s = input().strip()
out = []
i = 0
while i < len(s):
    j = i
    while j < len(s) and s[j] == s[i]:     # find the end of the run
        j += 1
    out.append(s[i] + str(j - i))
    i = j
print("".join(out))
```

Input:

```input
aaabbcdddd
```

Output:

```text
a3b2c1d4
```

## 5. Expand: a3b2c1 → aaabbc (counts can have several digits)

```python
s = input().strip()
out = ""
i = 0
while i < len(s):
    ch = s[i]
    i += 1
    num = 0
    while i < len(s) and s[i].isdigit():   # read the whole number
        num = num * 10 + int(s[i])
        i += 1
    out += ch * num
print(out)
```

Input:

```input
a3b12c1
```

Output:

```text
aaabbbbbbbbbbbbc
```

## 6. Reverse the words, and reverse each word

```python
s = input()
words = s.split()
print(" ".join(words[::-1]))
print(" ".join(w[::-1] for w in words))
```

Input:

```input
I   love  Zoho
```

Output:

```text
Zoho love I
I evol ohoZ
```

## 7. First non-repeating and first repeating character

```python
s = input().strip()
freq = {}
for ch in s:
    freq[ch] = freq.get(ch, 0) + 1
print(next((ch for ch in s if freq[ch] == 1), "none"))
seen = set()
for ch in s:
    if ch in seen:
        print(ch)
        break
    seen.add(ch)
```

Input:

```input
geeksforgeeks
```

Output:

```text
f
e
```

## 8. Longest word and its length

```python
words = input().split()
longest = max(words, key=len)          # the first one if several tie
print(longest, len(longest))
```

Input:

```input
zoho asks tricky string questions
```

Output:

```text
questions 9
```

## 9. Remove duplicate characters, keep the first

```python
s = input().strip()
out = ""
for ch in s:
    if ch not in out:
        out += ch
print(out)
```

Input:

```input
programming
```

Output:

```text
progamin
```

## 10. All substrings, and the longest palindromic substring

```python
s = input().strip()
subs = [s[i:j] for i in range(len(s)) for j in range(i + 1, len(s) + 1)]
print(len(subs), subs[:6])
best = ""
for i in range(len(s)):
    for j in range(i + 1, len(s) + 1):
        t = s[i:j]
        if t == t[::-1] and len(t) > len(best):
            best = t
print(best)
```

Input:

```input
abacdc
```

Output:

```text
21 ['a', 'ab', 'aba', 'abac', 'abacd', 'abacdc']
aba
```

A faster way (expand around each centre, O(n²) with no extra copies) is in the [DSA two pointers page](../2_dsa_patterns/02_two_pointers.md).

## 11. Count occurrences of a word (case-insensitive)

```python
text = input().lower().split()
word = input().strip().lower()
print(text.count(word))
```

Input:

```input
The cat and the hat and THE bat
the
```

Output:

```text
3
```

## 12. Sort characters by frequency, then alphabetically

```python
s = input().strip()
freq = {}
for ch in s:
    freq[ch] = freq.get(ch, 0) + 1
order = sorted(freq, key=lambda ch: (-freq[ch], ch))
print("".join(ch * freq[ch] for ch in order))
```

Input:

```input
tree
```

Output:

```text
eert
```

## 13. String rotation check

```python
a = input().strip()
b = input().strip()
print(len(a) == len(b) and b in a + a)
```

Input:

```input
zohocorp
corpzoho
```

Output:

```text
True
```

## 14. Valid brackets (stack)

```python
s = input().strip()
pairs = {")": "(", "]": "[", "}": "{"}
stack = []
ok = True
for ch in s:
    if ch in "([{":
        stack.append(ch)
    elif ch in pairs:
        if not stack or stack.pop() != pairs[ch]:
            ok = False
            break
print("valid" if ok and not stack else "invalid")
```

Input:

```input
{[()()]}
```

Output:

```text
valid
```

## 15. Check if one string is a subsequence of another

```python
small = input().strip()
big = input().strip()
i = 0
for ch in big:
    if i < len(small) and ch == small[i]:
        i += 1
print(i == len(small))
```

Input:

```input
ace
abcde
```

Output:

```text
True
```

## 16. Print the characters of a word in a Z / diagonal shape (Zoho round 2 style)

```python
s = input().strip()
n = len(s)
for i in range(n):
    print(" " * i + s[i])
```

Input:

```input
ZOHO
```

Output:

```text
Z
 O
  H
   O
```

## Try yourself
1. Find the minimum number of characters to delete to make two strings anagrams.
2. Convert a sentence to camelCase: `hello zoho world` → `helloZohoWorld`.
3. Check whether a string has balanced brackets, ignoring other characters.
4. Find the longest common prefix of a list of words.
