# 21 – Dictionaries (with every method)

A **dictionary** (`dict`) stores **key → value** pairs: `marks = {"anu": 95, "ravi": 82}`. You look a value up **by its key**, in O(1) on average, because a dict is a **hash table**.

- Keys must be **unique** and **hashable** (str, int, tuple; not list).
- Values can be anything.
- Since Python 3.7, a dict **remembers insertion order**.

**Where dicts are used in problems:** counting frequency, "seen before with its index" (two sum), grouping (anagrams), mapping one thing to another (roman numerals, phone keypad), memoisation.

```mermaid
flowchart LR
    K1["key 'anu'"] -->|hash| B1["slot 5: 95"]
    K2["key 'ravi'"] -->|hash| B2["slot 2: 82"]
    K3["key 'bala'"] -->|hash| B3["slot 7: 77"]
```

## 1. Creating

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `{k: v}` | A dict literal | `{"anu": 95, "ravi": 82}` | `{'anu': 95, 'ravi': 82}` |
| `{} / dict()` | Empty dict | `[{}, dict()]` | `[{}, {}]` |
| `dict(key=value)` | Keyword form (keys become strings) | `dict(a=1, b=2)` | `{'a': 1, 'b': 2}` |
| `dict(pairs)` | From a list of (key, value) pairs | `dict([("x", 1), ("y", 2)])` | `{'x': 1, 'y': 2}` |
| `dict(zip(keys, values))` | Two lists → a dict | `dict(zip(["a", "b"], [1, 2]))` | `{'a': 1, 'b': 2}` |
| `dict.fromkeys(keys, v)` | Every key gets the same starting value | `dict.fromkeys("abc", 0)` | `{'a': 0, 'b': 0, 'c': 0}` |
| `comprehension` | Build with a rule | `{x: x * x for x in range(1, 5)}` | `{1: 1, 2: 4, 3: 9, 4: 16}` |
| `duplicate keys` | The last value wins | `{"a": 1, "a": 2}` | `{'a': 2}` |
| `list as a key` | Not allowed: lists are unhashable | `{[1]: "x"}` | `raises TypeError: unhashable type: 'list'` |


## 2. Reading values

Each row starts from:

```python
d = {"anu": 95, "ravi": 82}
```

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `d[key]` | The value; **KeyError** if missing | `d["anu"]` | `95` |
| `d[missing]` | Error | `d["bala"]` | `raises KeyError: 'bala'` |
| `get(key)` | The value, or **None** if missing (no error) | `d.get("bala")` | `None (nothing changed)` |
| `get(key, default)` | The value, or default. Use it for counting: d.get(x, 0) + 1 | `d.get("bala", 0)` | `0` |
| `key in d` | Is this key present? (checks keys, not values) | `"anu" in d` | `True` |
| `value in d.values()` | Is this value present? (slower: O(n)) | `82 in d.values()` | `True` |
| `len(d)` | Number of keys | `len(d)` | `2` |


## 3. Adding, changing and removing

Each row starts from:

```python
d = {"anu": 95, "ravi": 82}
```

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `d[key] = v` | Add a new key or replace the value | `d["bala"] = 77` | `d = {'anu': 95, 'ravi': 82, 'bala': 77}` |
| `d[key] += 1` | Change a value; the key must exist | `d["anu"] += 1` | `d = {'anu': 96, 'ravi': 82}` |
| `setdefault(k, v)` | Return d[k]; if missing, first set it to v | `d.setdefault("bala", 0)` | `returns 0, d = {'anu': 95, 'ravi': 82, 'bala': 0}` |
| `setdefault for grouping` | Make a list the first time, then append | `d2 = {}; d2.setdefault("a", []).append(1)` | `d2 = {'a': [1]}` |
| `update(other)` | Add or replace from another dict | `d.update({"ravi": 90, "cid": 60})` | `d = {'anu': 95, 'ravi': 90, 'cid': 60}` |
| `\| (3.9+)` | New merged dict; the right side wins | `d \| {"ravi": 0}` | `{'anu': 95, 'ravi': 0}` |
| `pop(key)` | Remove the key and return its value | `d.pop("anu")` | `returns 95, d = {'ravi': 82}` |
| `pop(missing, default)` | No error with a default | `d.pop("x", -1)` | `-1` |
| `popitem()` | Remove and return the **last inserted** pair | `d.popitem()` | `returns ('ravi', 82), d = {'anu': 95}` |
| `del d[key]` | Remove a key | `del d["ravi"]` | `d = {'anu': 95}` |
| `clear()` | Remove everything | `d.clear()` | `d = {}` |
| `copy()` | Shallow copy | `c = d.copy(); c["new"] = 1` | `c = {'anu': 95, 'ravi': 82, 'new': 1}` |


## 4. Looping

Each row starts from:

```python
d = {"anu": 95, "ravi": 82, "bala": 77}
```

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `keys()` | All keys (a live view) | `list(d.keys())` | `['anu', 'ravi', 'bala']` |
| `values()` | All values | `list(d.values())` | `[95, 82, 77]` |
| `items()` | (key, value) pairs | `list(d.items())` | `[('anu', 95), ('ravi', 82), ('bala', 77)]` |
| `for k in d` | Looping a dict gives its keys | `[k for k in d]` | `['anu', 'ravi', 'bala']` |
| `for k, v in d.items()` | Key and value together (the usual way) | `[f"{k}={v}" for k, v in d.items()]` | `['anu=95', 'ravi=82', 'bala=77']` |
| `sorted by key` | Pairs in key order | `sorted(d.items())` | `[('anu', 95), ('bala', 77), ('ravi', 82)]` |
| `sorted by value` | Lowest marks first | `sorted(d.items(), key=lambda kv: kv[1])` | `[('bala', 77), ('ravi', 82), ('anu', 95)]` |
| `sorted by value, high first` | Keys, highest marks first | `sorted(d, key=d.get, reverse=True)` | `['anu', 'ravi', 'bala']` |
| `key with the max value` | max with key=d.get | `max(d, key=d.get)` | `'anu'` |
| `change while looping` | You can't add or remove keys while looping over the dict | `[d.pop(k) for k in d]` | `raises RuntimeError: dictionary changed size during iteration` |
| `loop over a copy` | Loop over list(d) when you need to delete | `[d.pop(k) for k in list(d) if d[k] < 80]` | `returns [77], d = {'anu': 95, 'ravi': 82}` |
| `invert` | Swap keys and values | `{v: k for k, v in d.items()}` | `{95: 'anu', 82: 'ravi', 77: 'bala'}` |
| `filter` | Keep only some pairs | `{k: v for k, v in d.items() if v >= 80}` | `{'anu': 95, 'ravi': 82}` |


## 5. Counting and grouping: the patterns you will use most

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `frequency in one line` | Comprehension with count (O(n²): fine for short strings) | `{ch: "banana".count(ch) for ch in "banana"}` | `{'b': 1, 'a': 3, 'n': 2}` |
| `first non-repeating char` | Count, then scan in order | `next(c for c in "swiss" if "swiss".count(c) == 1)` | `'w'` |


The O(n) way, written as a loop (the version to use in an exam):

```python
s = input().strip()
freq = {}
for ch in s:
    freq[ch] = freq.get(ch, 0) + 1      # 0 the first time, then +1
print(freq)

for ch in s:                              # first character that appears once
    if freq[ch] == 1:
        print("first unique:", ch)
        break
```

Input:

```input
swiss
```

Output:

```text
{'s': 3, 'w': 1, 'i': 1}
first unique: w
```

**Group anagrams** (sorted word → list of words) and **two sum** (number → index seen so far):

```python
words = ["eat", "tea", "tan", "ate", "nat", "bat"]
groups = {}
for w in words:
    key = "".join(sorted(w))             # eat, tea, ate all become "aet"
    if key not in groups:
        groups[key] = []
    groups[key].append(w)
print(list(groups.values()))

a = [2, 7, 11, 15]
target = 18
seen = {}                                 # number -> its index
for i in range(len(a)):
    need = target - a[i]
    if need in seen:
        print(seen[need], i)
        break
    seen[a[i]] = i
```

Output:

```text
[['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
1 2
```

## 6. Nested dicts

Each row starts from:

```python
students = {"anu": {"maths": 90, "cs": 98}, "ravi": {"maths": 75, "cs": 88}}
```

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `d[a][b]` | Read a nested value | `students["anu"]["cs"]` | `98` |
| `add nested` | Add a new inner key | `students["ravi"]["eng"] = 70` | `students = {'anu': {'maths': 90, 'cs': 98}, 'ravi': {'maths': 75, 'cs': 88, 'eng': 70}}` |
| `total per student` | Comprehension over items | `{n: sum(m.values()) for n, m in students.items()}` | `{'anu': 188, 'ravi': 163}` |
| `safe nested get` | get with a default dict | `students.get("bala", {}).get("cs", 0)` | `0` |
