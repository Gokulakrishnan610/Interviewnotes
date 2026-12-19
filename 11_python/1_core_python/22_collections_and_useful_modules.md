# 22 – collections, heapq, bisect, itertools, functools

These standard-library modules are allowed in coding rounds and save a lot of code. Each section shows every useful function with a real result.

| Need | Use |
|---|---|
| Count things | `collections.Counter` |
| A dict that creates missing keys | `collections.defaultdict` |
| Queue / stack with fast both ends | `collections.deque` |
| Smallest item fast, top-k | `heapq` |
| Binary search in a sorted list | `bisect` |
| All permutations / combinations | `itertools` |
| Cache a recursive function | `functools.lru_cache` / `cache` |
| Sort with a custom compare function | `functools.cmp_to_key` |

## 1. Counter: counting made easy

Each row starts from:

```python
from collections import Counter
c = Counter("banana")
```

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `Counter(iterable)` | Counts each item | `c` | `Counter({'a': 3, 'n': 2, 'b': 1})` |
| `c[x]` | Count of x; **0** if missing (no KeyError) | `(c["a"], c["z"])` | `(3, 0)` |
| `most_common(k)` | The k most common (item, count) pairs | `c.most_common(2)` | `[('a', 3), ('n', 2)]` |
| `most_common()` | All pairs, highest count first | `c.most_common()` | `[('a', 3), ('n', 2), ('b', 1)]` |
| `elements()` | Each item repeated count times | `sorted(c.elements())` | `['a', 'a', 'a', 'b', 'n', 'n']` |
| `update(iterable)` | Add more counts | `c.update("aa")` | `c = Counter({'a': 5, 'n': 2, 'b': 1})` |
| `subtract(iterable)` | Remove counts (can go negative) | `c.subtract("an")` | `c = Counter({'a': 2, 'b': 1, 'n': 1})` |
| `total()` | Sum of all counts (3.10+) | `c.total()` | `6` |
| `Counter == Counter` | Same counts: an anagram check | `Counter("listen") == Counter("silent")` | `True` |
| `+ and -` | Add counts / subtract (drops ≤ 0) | `Counter("aab") - Counter("ab")` | `Counter({'a': 1})` |
| `& and \|` | Min / max of each count | `Counter("aab") & Counter("abb")` | `Counter({'a': 1, 'b': 1})` |
| `from a list` | Count words or numbers | `Counter([3, 1, 3, 2, 3]).most_common(1)[0]` | `(3, 3)` |
| `dict(c)` | Turn into a normal dict | `dict(Counter("abca"))` | `{'a': 2, 'b': 1, 'c': 1}` |


## 2. defaultdict: no more "if key not in d"

Each row starts from:

```python
from collections import defaultdict
```

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `defaultdict(int)` | Missing keys start at 0: perfect for counting | `d = defaultdict(int); d["x"] += 1; d["x"] += 1` | `d = defaultdict(<class 'int'>, {'x': 2})` |
| `defaultdict(list)` | Missing keys start as []: perfect for grouping | `g = defaultdict(list); g["even"].append(2); g["odd"].append(1)` | `g = defaultdict(<class 'list'>, {'even': [2], 'odd': [1]})` |
| `defaultdict(set)` | Missing keys start as an empty set | `g = defaultdict(set); g[1].add(2); g[1].add(2)` | `g = defaultdict(<class 'set'>, {1: {2}})` |
| `graph as adjacency list` | defaultdict(list) for edges | `g = defaultdict(list); [g[u].append(v) or g[v].append(u) for u, v in [(0, 1), (0, 2)]]; g = dict(g)` | `g = {0: [1, 2], 1: [0], 2: [0]}` |
| `reading creates the key` | Even a read adds the key | `d = defaultdict(int); x = d["new"]` | `d = defaultdict(<class 'int'>, {'new': 0}), x = 0` |


## 3. deque: fast queue and stack

A **deque** (double-ended queue) adds and removes at **both ends in O(1)**. A list is O(n) at the front. Use deque for BFS and sliding windows.

Each row starts from:

```python
from collections import deque
q = deque([1, 2, 3])
```

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `append(x)` | Add at the right end | `q.append(4)` | `q = deque([1, 2, 3, 4])` |
| `appendleft(x)` | Add at the left end | `q.appendleft(0)` | `q = deque([0, 1, 2, 3])` |
| `pop()` | Remove from the right | `q.pop()` | `returns 3, q = deque([1, 2])` |
| `popleft()` | Remove from the left: queue dequeue | `q.popleft()` | `returns 1, q = deque([2, 3])` |
| `extend / extendleft` | Add many (extendleft reverses their order) | `q.extendleft([8, 9])` | `q = deque([9, 8, 1, 2, 3])` |
| `q[0], q[-1]` | Peek at both ends | `(q[0], q[-1])` | `(1, 3)` |
| `rotate(k)` | Rotate right by k (negative = left) | `q.rotate(1)` | `q = deque([3, 1, 2])` |
| `deque(maxlen=n)` | Keeps only the last n items | `w = deque(maxlen=2); w.extend([1, 2, 3])` | `w = deque([2, 3], maxlen=2)` |
| `empty check` | An empty deque is falsy | `bool(deque())` | `False` |
| `popleft on empty` | Error | `deque().popleft()` | `raises IndexError: pop from an empty deque` |


## 4. namedtuple and OrderedDict

Each row starts from:

```python
from collections import namedtuple, OrderedDict
```

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `namedtuple` | A tuple with named fields | `P = namedtuple("P", "x y"); p = P(3, 4); r = (p.x, p[1])` | `p = P(x=3, y=4), r = (3, 4)` |
| `OrderedDict.move_to_end` | Move a key to the end (LRU cache trick) | `o = OrderedDict(a=1, b=2, c=3); o.move_to_end("a"); r = list(o)` | `o = OrderedDict({'b': 2, 'c': 3, 'a': 1}), r = ['b', 'c', 'a']` |
| `popitem(last=False)` | Remove the oldest key | `o = OrderedDict(a=1, b=2); r = o.popitem(last=False)` | `o = OrderedDict({'b': 2}), r = ('a', 1)` |


## 5. heapq: always get the smallest fast

`heapq` turns a **list** into a **min-heap**: `h[0]` is always the smallest. Push and pop are O(log n). For a max-heap, push negative numbers.

Each row starts from:

```python
import heapq
h = [5, 1, 8, 3]
```

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `heapify(list)` | Rearrange a list into a heap in O(n) | `heapq.heapify(h)` | `h = [1, 3, 8, 5]` |
| `heappush(h, x)` | Add x | `heapq.heapify(h); heapq.heappush(h, 0)` | `h = [0, 1, 8, 5, 3]` |
| `heappop(h)` | Remove and return the smallest | `heapq.heapify(h); r = heapq.heappop(h)` | `h = [3, 5, 8], r = 1` |
| `h[0]` | Peek at the smallest | `heapq.heapify(h); r = h[0]` | `h = [1, 3, 8, 5], r = 1` |
| `heappushpop(h, x)` | Push x, then pop the smallest (fast) | `heapq.heapify(h); r = heapq.heappushpop(h, 2)` | `h = [2, 3, 8, 5], r = 1` |
| `heapreplace(h, x)` | Pop the smallest, then push x | `heapq.heapify(h); r = heapq.heapreplace(h, 9)` | `h = [3, 5, 8, 9], r = 1` |
| `nlargest(k, it)` | The k largest, biggest first | `heapq.nlargest(2, h)` | `[8, 5]` |
| `nsmallest(k, it)` | The k smallest | `heapq.nsmallest(2, h)` | `[1, 3]` |
| `nlargest with key` | Top k by a rule | `heapq.nlargest(1, ["aa", "b", "cccc"], key=len)` | `['cccc']` |
| `max-heap trick` | Store -x, negate when popping | `m = []; [heapq.heappush(m, -x) for x in h]; r = -heapq.heappop(m)` | `m = [-5, -3, -1], r = 8` |
| `heap of tuples` | Ordered by the first item, then the second | `t = [(3, "c"), (1, "a")]; heapq.heapify(t); r = t[0]` | `t = [(1, 'a'), (3, 'c')], r = (1, 'a')` |
| `merge sorted lists` | heapq.merge | `list(heapq.merge([1, 4], [2, 3]))` | `[1, 2, 3, 4]` |


## 6. bisect: binary search on a sorted list

Each row starts from:

```python
import bisect
a = [1, 3, 3, 3, 7, 9]
```

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `bisect_left(a, x)` | First index where x could go (index of the first x) | `bisect.bisect_left(a, 3)` | `1` |
| `bisect_right(a, x)` | Index after the last x | `bisect.bisect_right(a, 3)` | `4` |
| `count of x` | right − left | `bisect.bisect_right(a, 3) - bisect.bisect_left(a, 3)` | `3` |
| `is x present?` | Check the index found | `(lambda i: i < len(a) and a[i] == 7)(bisect.bisect_left(a, 7))` | `True` |
| `numbers < x` | bisect_left gives how many are smaller | `bisect.bisect_left(a, 7)` | `4` |
| `insort(a, x)` | Insert and keep the list sorted | `bisect.insort(a, 5)` | `a = [1, 3, 3, 3, 5, 7, 9]` |


## 7. itertools: combinations without writing loops

Each row starts from:

```python
from itertools import permutations, combinations, combinations_with_replacement, product, accumulate, groupby, chain, count, islice
```

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `permutations(it)` | Every ordering | `["".join(p) for p in permutations("abc")]` | `['abc', 'acb', 'bac', 'bca', 'cab', 'cba']` |
| `permutations(it, r)` | Orderings of length r | `list(permutations([1, 2, 3], 2))` | `[(1, 2), (1, 3), (2, 1), (2, 3), (3, 1), (3, 2)]` |
| `combinations(it, r)` | Choose r, order doesn't matter | `list(combinations([1, 2, 3], 2))` | `[(1, 2), (1, 3), (2, 3)]` |
| `combinations_with_replacement` | Items may repeat | `list(combinations_with_replacement("ab", 2))` | `[('a', 'a'), ('a', 'b'), ('b', 'b')]` |
| `product(a, b)` | Every pair: a nested loop | `list(product([0, 1], "xy"))` | `[(0, 'x'), (0, 'y'), (1, 'x'), (1, 'y')]` |
| `product(repeat=n)` | All n-digit binary strings | `["".join(p) for p in product("01", repeat=2)]` | `['00', '01', '10', '11']` |
| `all subsets` | combinations of every size | `[list(c) for r in range(3) for c in combinations([1, 2], r)]` | `[[], [1], [2], [1, 2]]` |
| `accumulate(it)` | Running totals: a prefix sum | `list(accumulate([3, 1, 4, 1]))` | `[3, 4, 8, 9]` |
| `accumulate(it, func)` | Running max | `list(accumulate([3, 1, 4, 1, 5], max))` | `[3, 3, 4, 4, 5]` |
| `groupby(it)` | Groups of equal neighbours: run-length encoding | `"".join(f"{k}{len(list(g))}" for k, g in groupby("aaabccdd"))` | `'a3b1c2d2'` |
| `chain(a, b)` | Join iterables | `list(chain([1, 2], [3]))` | `[1, 2, 3]` |
| `count + islice` | Infinite counter, take the first n | `list(islice(count(10, 5), 3))` | `[10, 15, 20]` |


## 8. functools

Each row starts from:

```python
from functools import lru_cache, cache, reduce, cmp_to_key
```

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `reduce(f, it)` | Fold a list into one value | `reduce(lambda x, y: x * y, [1, 2, 3, 4])` | `24` |
| `cmp_to_key` | Sort with a compare function: "largest number" problem | `"".join(sorted(["3", "30", "34", "5", "9"], key=cmp_to_key(lambda a, b: -1 if a + b > b + a else 1)))` | `'9534330'` |
| `@lru_cache / @cache` | Remember results of a function: instant memoisation | `f = cache(lambda n: n); r = f(5)` | `r = 5` |


```python
from functools import lru_cache

@lru_cache(maxsize=None)          # remember every answer
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib(80))
print(fib.cache_info().hits > 0)
```

Output:

```text
23416728348467685
True
```

Without the cache, `fib(80)` would take years: each call makes two more calls. With it, each `fib(n)` is computed once.

## 9. string and sys

Each row starts from:

```python
import string, sys
```

| Function | What it does / when to use it | Example | Result |
|---|---|---|---|
| `string.ascii_lowercase` | 'abc...z' | `string.ascii_lowercase` | `'abcdefghijklmnopqrstuvwxyz'` |
| `string.ascii_uppercase` | 'ABC...Z' | `string.ascii_uppercase[:5]` | `'ABCDE'` |
| `string.digits` | '0123456789' | `string.digits` | `'0123456789'` |
| `string.punctuation` | All punctuation characters | `len(string.punctuation)` | `32` |
| `sys.maxsize` | Largest normal int index (ints themselves have no limit) | `sys.maxsize` | `9223372036854775807` |
| `sys.setrecursionlimit(n)` | Allow deeper recursion (default about 1000) | `sys.getrecursionlimit() >= 1000` | `True` |
| `sys.stdin.readline` | Faster input for very big inputs | `callable(sys.stdin.readline)` | `True` |
