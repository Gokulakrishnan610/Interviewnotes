# 18 – String: Every Method

Every `str` method with what it does, when to use it, an example and the real result. Strings are **immutable**: no method changes the string; each one **returns a new string** (or a number, bool or list). So you must save the result: `s = s.upper()`.

## Methods at a glance

| Group | Methods |
|---|---|
| Case | `upper` `lower` `capitalize` `title` `swapcase` `casefold` |
| Checks (return True/False) | `isalpha` `isdigit` `isnumeric` `isdecimal` `isalnum` `isspace` `isupper` `islower` `istitle` `isidentifier` `isprintable` `isascii` `startswith` `endswith` |
| Search | `find` `rfind` `index` `rindex` `count` `in` |
| Trim and pad | `strip` `lstrip` `rstrip` `center` `ljust` `rjust` `zfill` `removeprefix` `removesuffix` `expandtabs` |
| Split and join | `split` `rsplit` `splitlines` `partition` `rpartition` `join` |
| Replace and translate | `replace` `translate` `maketrans` |
| Format | `format` `format_map` and f-strings |
| Bytes | `encode` |

## 1. Changing case

Each row starts from:

```python
s = "hello World"
```

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `upper()` | All capitals | `s.upper()` | `'HELLO WORLD'` |
| `lower()` | All small letters. Use it to compare ignoring case | `s.lower()` | `'hello world'` |
| `capitalize()` | First letter capital, **rest lower** | `s.capitalize()` | `'Hello world'` |
| `title()` | First letter of every word capital | `s.title()` | `'Hello World'` |
| `swapcase()` | Capitals ↔ small | `s.swapcase()` | `'HELLO wORLD'` |
| `casefold()` | Stronger lower() for comparing any language | `"Straße".casefold()` | `'strasse'` |
| `save the result` | Methods return a new string; s itself never changes, so store the result | `t = s.upper()` | `t = 'HELLO WORLD'` |


## 2. Checking characters (return True / False)

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `isalpha()` | Only letters (no spaces, no digits) | `["abc".isalpha(), "ab c".isalpha(), "ab1".isalpha()]` | `[True, False, False]` |
| `isdigit()` | Only digits 0-9 (and digit symbols like ²) | `["123".isdigit(), "12.3".isdigit(), "-5".isdigit()]` | `[True, False, False]` |
| `isdecimal()` | Only 0-9; the safest check before int() | `["123".isdecimal(), "²".isdecimal()]` | `[True, False]` |
| `isnumeric()` | Digits plus fractions like ½ | `["½".isnumeric(), "½".isdigit()]` | `[True, False]` |
| `isalnum()` | Letters or digits only | `["abc123".isalnum(), "abc_123".isalnum()]` | `[True, False]` |
| `isspace()` | Only whitespace | `["  \t".isspace(), "".isspace()]` | `[True, False]` |
| `isupper() / islower()` | All letters are capitals / small | `["ABC1".isupper(), "abC".islower()]` | `[True, False]` |
| `istitle()` | Each word starts with a capital | `["Hello World".istitle(), "Hello world".istitle()]` | `[True, False]` |
| `isidentifier()` | A valid variable name | `["my_var".isidentifier(), "2var".isidentifier()]` | `[True, False]` |
| `isascii()` | Only ASCII characters | `["abc".isascii(), "é".isascii()]` | `[True, False]` |
| `isprintable()` | No control characters like \n | `["ab".isprintable(), "a\nb".isprintable()]` | `[True, False]` |
| `startswith(p)` | Begins with p | `"python".startswith("py")` | `True` |
| `startswith(tuple)` | Begins with any of these | `"python".startswith(("ja", "py"))` | `True` |
| `endswith(p)` | Ends with p | `"notes.md".endswith(".md")` | `True` |
| `a single char` | Check one character with the same methods | `[c.isupper() for c in "aB1"]` | `[False, True, False]` |


## 3. Searching

Each row starts from:

```python
s = "banana"
```

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `x in s` | Is x a substring? | `"nan" in s` | `True` |
| `find(x)` | First position of x, **-1 if missing** (safe) | `s.find("an")` | `1` |
| `find(missing)` | -1, no error | `s.find("z")` | `-1` |
| `find(x, start)` | Search from start | `s.find("an", 2)` | `3` |
| `rfind(x)` | Last position | `s.rfind("an")` | `3` |
| `index(x)` | Like find, but **raises an error** if missing | `s.index("an")` | `1` |
| `index(missing)` | Error | `s.index("z")` | `raises ValueError: substring not found` |
| `rindex(x)` | Last position, error if missing | `s.rindex("a")` | `5` |
| `count(x)` | Number of non-overlapping occurrences | `s.count("a")` | `3` |
| `count overlapping?` | "ana" appears twice overlapping, count finds 1 | `s.count("ana")` | `1` |
| `all positions` | Every index where a character appears | `[i for i, c in enumerate(s) if c == "a"]` | `[1, 3, 5]` |


## 4. Trimming and padding

Each row starts from:

```python
s = "  hi there  "
```

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `strip()` | Remove spaces (and \n, \t) from both ends. Always use with input() | `s.strip()` | `'hi there'` |
| `lstrip() / rstrip()` | Only the left / right end | `[s.lstrip(), s.rstrip()]` | `['hi there  ', '  hi there']` |
| `strip(chars)` | Remove any of these characters from both ends | `"xxhixx".strip("x")` | `'hi'` |
| `strip(chars) is a set` | Removes any of the characters, not the word | `"abcHIcba".strip("abc")` | `'HI'` |
| `removeprefix(p)` | Remove an exact prefix (3.9+) | `"unhappy".removeprefix("un")` | `'happy'` |
| `removesuffix(p)` | Remove an exact suffix (3.9+) | `"file.txt".removesuffix(".txt")` | `'file'` |
| `center(w, ch)` | Centre in width w | `"hi".center(8, "*")` | `'***hi***'` |
| `ljust(w, ch)` | Pad on the right | `"hi".ljust(5, ".")` | `'hi...'` |
| `rjust(w, ch)` | Pad on the left: line up numbers | `"42".rjust(5)` | `'   42'` |
| `zfill(w)` | Pad with zeros on the left (keeps a minus sign first) | `["42".zfill(5), "-42".zfill(5)]` | `['00042', '-0042']` |
| `expandtabs(n)` | Replace tabs with spaces | `"a\tb".expandtabs(4)` | `'a   b'` |


## 5. Splitting and joining

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `split()` | Split on any whitespace, ignoring extra spaces. Use it for input | `"  4   8 15 ".split()` | `['4', '8', '15']` |
| `split(sep)` | Split on an exact separator | `"a,b,,c".split(",")` | `['a', 'b', '', 'c']` |
| `split(sep, max)` | At most max splits | `"a-b-c-d".split("-", 2)` | `['a', 'b', 'c-d']` |
| `rsplit(sep, max)` | Split from the right | `"a-b-c-d".rsplit("-", 1)` | `['a-b-c', 'd']` |
| `splitlines()` | Split into lines | `"line1\nline2\n".splitlines()` | `['line1', 'line2']` |
| `partition(sep)` | (before, sep, after) at the first sep | `"key=value=x".partition("=")` | `('key', '=', 'value=x')` |
| `rpartition(sep)` | At the last sep | `"path/to/file.txt".rpartition("/")` | `('path/to', '/', 'file.txt')` |
| `join(list)` | Glue a list of strings with this string between them | `"-".join(["2026", "12", "19"])` | `'2026-12-19'` |
| `"".join` | Join characters back into a word | `"".join(["z", "o", "h", "o"])` | `'zoho'` |
| `join needs strings` | Numbers must be converted first | `"".join([1, 2])` | `raises TypeError: sequence item 0: expected str instance, int found` |
| `join with map` | Convert then join | `" ".join(map(str, [1, 2, 3]))` | `'1 2 3'` |
| `list(s)` | String → list of characters | `list("abc")` | `['a', 'b', 'c']` |


## 6. Replacing

Each row starts from:

```python
s = "one two one"
```

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `replace(old, new)` | Replace **every** occurrence | `s.replace("one", "1")` | `'1 two 1'` |
| `replace(old, new, count)` | Only the first count occurrences | `s.replace("one", "1", 1)` | `'1 two one'` |
| `replace to delete` | Replace with "" to remove | `s.replace(" ", "")` | `'onetwoone'` |
| `maketrans + translate` | Replace many single characters at once | `"hello".translate(str.maketrans("el", "ip"))` | `'hippo'` |
| `translate to delete` | Third argument: characters to delete | `"h.e,l!lo".translate(str.maketrans("", "", ".,!"))` | `'hello'` |


## 7. Formatting

Each row starts from:

```python
name = "GK"
score = 92.456
```

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `f-string` | Put values inside a string. The modern, preferred way | `f"{name} scored {score}"` | `'GK scored 92.456'` |
| `:.2f` | Two decimal places | `f"{score:.2f}"` | `'92.46'` |
| `:5d / :<5 / :>5 / :^5` | Width and alignment | `f"[{42:5d}][{'ab':<5}][{'ab':>5}][{'ab':^5}]"` | `'[   42][ab   ][   ab][ ab  ]'` |
| `:05d` | Zero padding | `f"{7:05d}"` | `'00007'` |
| `:,` | Thousands separator | `f"{1234567:,}"` | `'1,234,567'` |
| `:b :o :x` | Binary, octal, hex | `f"{10:b} {10:o} {255:x}"` | `'1010 12 ff'` |
| `:%` | Percentage | `f"{0.256:.1%}"` | `'25.6%'` |
| `{x=}` | Debug print: name and value (3.8+) | `f"{score=}"` | `'score=92.456'` |
| `format()` | The older way | `"{} scored {:.1f}".format(name, score)` | `'GK scored 92.5'` |
| `format by name` | Named fields | `"{n} is {a}".format(n=name, a=22)` | `'GK is 22'` |
| `% formatting` | The oldest way (still seen in old code) | `"%s has %d marks" % (name, 92)` | `'GK has 92 marks'` |
| `format_map(dict)` | Fill fields from a dict | `"{x}-{y}".format_map({"x": 1, "y": 2})` | `'1-2'` |


## 8. Indexing, slicing and operators

Each row starts from:

```python
s = "python"
```

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `s[i]` | One character | `s[0]` | `'p'` |
| `s[-1]` | Last character | `s[-1]` | `'n'` |
| `s[a:b]` | Substring a ... b − 1 | `s[1:4]` | `'yth'` |
| `s[::-1]` | Reversed string | `s[::-1]` | `'nohtyp'` |
| `palindrome check` | Equal to its reverse | `s == s[::-1]` | `False` |
| `s[i] = x` | Strings can't be changed | `s[0] = "P"` | `raises TypeError: 'str' object does not support item assignment` |
| `change one char` | Build a new string | `s[:0] + "P" + s[1:]` | `'Python'` |
| `+` | Join two strings | `s + "3"` | `'python3'` |
| `*` | Repeat | `"ab" * 3` | `'ababab'` |
| `< > ==` | Compare alphabetically (by character codes) | `["apple" < "banana", "Zoo" < "apple"]` | `[True, True]` |
| `len(s)` | Number of characters | `len(s)` | `6` |
| `sorted(s)` | Sorted characters as a list | `sorted(s)` | `['h', 'n', 'o', 'p', 't', 'y']` |
| `"".join(sorted(s))` | Sorted string. Use it as an anagram key | `"".join(sorted(s))` | `'hnopty'` |
| `encode()` | String → bytes | `"hi".encode()` | `b'hi'` |
| `ord / chr` | Character ↔ code | `[ord("a"), chr(65)]` | `[97, 'A']` |


## 9. Common recipes

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `count vowels` | sum over a condition | `sum(1 for c in "programming" if c in "aeiou")` | `3` |
| `reverse words` | split, reverse, join | `" ".join("i love python".split()[::-1])` | `'python love i'` |
| `reverse each word` | Reverse every word, keep the order | `" ".join(w[::-1] for w in "i love python".split())` | `'i evol nohtyp'` |
| `capitalize each word` | title() | `"zoho round one".title()` | `'Zoho Round One'` |
| `remove duplicates, keep order` | dict.fromkeys keeps the first time each char is seen | `"".join(dict.fromkeys("programming"))` | `'progamin'` |
| `character frequency` | Counter (page 22) | `dict(__import__("collections").Counter("banana"))` | `{'b': 1, 'a': 3, 'n': 2}` |
| `only letters` | Filter with isalpha | `"".join(c for c in "a1-b2 c" if c.isalpha())` | `'abc'` |
| `is anagram` | Same sorted characters | `sorted("listen") == sorted("silent")` | `True` |
| `words longer than 3` | Comprehension over split | `[w for w in "a big cat sat quietly".split() if len(w) > 3]` | `['quietly']` |
| `number to string and back` | str() and int() | `int(str(123)[::-1])` | `321` |
