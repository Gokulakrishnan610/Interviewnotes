@out 11_python/1_core_python/18_string_methods.md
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

@setup s = "hello World"
|> upper() | All capitals | s.upper()
|> lower() | All small letters. Use it to compare ignoring case | s.lower()
|> capitalize() | First letter capital, **rest lower** | s.capitalize()
|> title() | First letter of every word capital | s.title()
|> swapcase() | Capitals ↔ small | s.swapcase()
|> casefold() | Stronger lower() for comparing any language | "Straße".casefold()
|> save the result | Methods return a new string; s itself never changes, so store the result | t = s.upper()

## 2. Checking characters (return True / False)

|> isalpha() | Only letters (no spaces, no digits) | ["abc".isalpha(), "ab c".isalpha(), "ab1".isalpha()]
|> isdigit() | Only digits 0-9 (and digit symbols like ²) | ["123".isdigit(), "12.3".isdigit(), "-5".isdigit()]
|> isdecimal() | Only 0-9; the safest check before int() | ["123".isdecimal(), "²".isdecimal()]
|> isnumeric() | Digits plus fractions like ½ | ["½".isnumeric(), "½".isdigit()]
|> isalnum() | Letters or digits only | ["abc123".isalnum(), "abc_123".isalnum()]
|> isspace() | Only whitespace | ["  \t".isspace(), "".isspace()]
|> isupper() / islower() | All letters are capitals / small | ["ABC1".isupper(), "abC".islower()]
|> istitle() | Each word starts with a capital | ["Hello World".istitle(), "Hello world".istitle()]
|> isidentifier() | A valid variable name | ["my_var".isidentifier(), "2var".isidentifier()]
|> isascii() | Only ASCII characters | ["abc".isascii(), "é".isascii()]
|> isprintable() | No control characters like \n | ["ab".isprintable(), "a\nb".isprintable()]
|> startswith(p) | Begins with p | "python".startswith("py")
|> startswith(tuple) | Begins with any of these | "python".startswith(("ja", "py"))
|> endswith(p) | Ends with p | "notes.md".endswith(".md")
|> a single char | Check one character with the same methods | [c.isupper() for c in "aB1"]

## 3. Searching

@setup s = "banana"
|> x in s | Is x a substring? | "nan" in s
|> find(x) | First position of x, **-1 if missing** (safe) | s.find("an")
|> find(missing) | -1, no error | s.find("z")
|> find(x, start) | Search from start | s.find("an", 2)
|> rfind(x) | Last position | s.rfind("an")
|> index(x) | Like find, but **raises an error** if missing | s.index("an")
|> index(missing) | Error | s.index("z")
|> rindex(x) | Last position, error if missing | s.rindex("a")
|> count(x) | Number of non-overlapping occurrences | s.count("a")
|> count overlapping? | "ana" appears twice overlapping, count finds 1 | s.count("ana")
|> all positions | Every index where a character appears | [i for i, c in enumerate(s) if c == "a"]

## 4. Trimming and padding

@setup s = "  hi there  "
|> strip() | Remove spaces (and \n, \t) from both ends. Always use with input() | s.strip()
|> lstrip() / rstrip() | Only the left / right end | [s.lstrip(), s.rstrip()]
|> strip(chars) | Remove any of these characters from both ends | "xxhixx".strip("x")
|> strip(chars) is a set | Removes any of the characters, not the word | "abcHIcba".strip("abc")
|> removeprefix(p) | Remove an exact prefix (3.9+) | "unhappy".removeprefix("un")
|> removesuffix(p) | Remove an exact suffix (3.9+) | "file.txt".removesuffix(".txt")
|> center(w, ch) | Centre in width w | "hi".center(8, "*")
|> ljust(w, ch) | Pad on the right | "hi".ljust(5, ".")
|> rjust(w, ch) | Pad on the left: line up numbers | "42".rjust(5)
|> zfill(w) | Pad with zeros on the left (keeps a minus sign first) | ["42".zfill(5), "-42".zfill(5)]
|> expandtabs(n) | Replace tabs with spaces | "a\tb".expandtabs(4)

## 5. Splitting and joining

|> split() | Split on any whitespace, ignoring extra spaces. Use it for input | "  4   8 15 ".split()
|> split(sep) | Split on an exact separator | "a,b,,c".split(",")
|> split(sep, max) | At most max splits | "a-b-c-d".split("-", 2)
|> rsplit(sep, max) | Split from the right | "a-b-c-d".rsplit("-", 1)
|> splitlines() | Split into lines | "line1\nline2\n".splitlines()
|> partition(sep) | (before, sep, after) at the first sep | "key=value=x".partition("=")
|> rpartition(sep) | At the last sep | "path/to/file.txt".rpartition("/")
|> join(list) | Glue a list of strings with this string between them | "-".join(["2026", "12", "19"])
|> "".join | Join characters back into a word | "".join(["z", "o", "h", "o"])
|> join needs strings | Numbers must be converted first | "".join([1, 2])
|> join with map | Convert then join | " ".join(map(str, [1, 2, 3]))
|> list(s) | String → list of characters | list("abc")

## 6. Replacing

@setup s = "one two one"
|> replace(old, new) | Replace **every** occurrence | s.replace("one", "1")
|> replace(old, new, count) | Only the first count occurrences | s.replace("one", "1", 1)
|> replace to delete | Replace with "" to remove | s.replace(" ", "")
|> maketrans + translate | Replace many single characters at once | "hello".translate(str.maketrans("el", "ip"))
|> translate to delete | Third argument: characters to delete | "h.e,l!lo".translate(str.maketrans("", "", ".,!"))

## 7. Formatting

@setup name = "GK"
@setup score = 92.456
|> f-string | Put values inside a string. The modern, preferred way | f"{name} scored {score}"
|> :.2f | Two decimal places | f"{score:.2f}"
|> :5d / :<5 / :>5 / :^5 | Width and alignment | f"[{42:5d}][{'ab':<5}][{'ab':>5}][{'ab':^5}]"
|> :05d | Zero padding | f"{7:05d}"
|> :, | Thousands separator | f"{1234567:,}"
|> :b :o :x | Binary, octal, hex | f"{10:b} {10:o} {255:x}"
|> :% | Percentage | f"{0.256:.1%}"
|> {x=} | Debug print: name and value (3.8+) | f"{score=}"
|> format() | The older way | "{} scored {:.1f}".format(name, score)
|> format by name | Named fields | "{n} is {a}".format(n=name, a=22)
|> % formatting | The oldest way (still seen in old code) | "%s has %d marks" % (name, 92)
|> format_map(dict) | Fill fields from a dict | "{x}-{y}".format_map({"x": 1, "y": 2})

## 8. Indexing, slicing and operators

@setup s = "python"
|> s[i] | One character | s[0]
|> s[-1] | Last character | s[-1]
|> s[a:b] | Substring a ... b − 1 | s[1:4]
|> s[::-1] | Reversed string | s[::-1]
|> palindrome check | Equal to its reverse | s == s[::-1]
|> s[i] = x | Strings can't be changed | s[0] = "P"
|> change one char | Build a new string | s[:0] + "P" + s[1:]
|> + | Join two strings | s + "3"
|> * | Repeat | "ab" * 3
|> < > == | Compare alphabetically (by character codes) | ["apple" < "banana", "Zoo" < "apple"]
|> len(s) | Number of characters | len(s)
|> sorted(s) | Sorted characters as a list | sorted(s)
|> "".join(sorted(s)) | Sorted string. Use it as an anagram key | "".join(sorted(s))
|> encode() | String → bytes | "hi".encode()
|> ord / chr | Character ↔ code | [ord("a"), chr(65)]

## 9. Common recipes

|> count vowels | sum over a condition | sum(1 for c in "programming" if c in "aeiou")
|> reverse words | split, reverse, join | " ".join("i love python".split()[::-1])
|> reverse each word | Reverse every word, keep the order | " ".join(w[::-1] for w in "i love python".split())
|> capitalize each word | title() | "zoho round one".title()
|> remove duplicates, keep order | dict.fromkeys keeps the first time each char is seen | "".join(dict.fromkeys("programming"))
|> character frequency | Counter (page 22) | dict(__import__("collections").Counter("banana"))
|> only letters | Filter with isalpha | "".join(c for c in "a1-b2 c" if c.isalpha())
|> is anagram | Same sorted characters | sorted("listen") == sorted("silent")
|> words longer than 3 | Comprehension over split | [w for w in "a big cat sat quietly".split() if len(w) > 3]
|> number to string and back | str() and int() | int(str(123)[::-1])
