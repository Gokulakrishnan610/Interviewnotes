@out 11_python/1_core_python/22_collections_and_useful_modules.md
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

@setup from collections import Counter
@setup c = Counter("banana")
|> Counter(iterable) | Counts each item | c
|> c[x] | Count of x; **0** if missing (no KeyError) | (c["a"], c["z"])
|> most_common(k) | The k most common (item, count) pairs | c.most_common(2)
|> most_common() | All pairs, highest count first | c.most_common()
|> elements() | Each item repeated count times | sorted(c.elements())
|> update(iterable) | Add more counts | c.update("aa")
|> subtract(iterable) | Remove counts (can go negative) | c.subtract("an")
|> total() | Sum of all counts (3.10+) | c.total()
|> Counter == Counter | Same counts: an anagram check | Counter("listen") == Counter("silent")
|> + and - | Add counts / subtract (drops ≤ 0) | Counter("aab") - Counter("ab")
|> & and \| | Min / max of each count | Counter("aab") & Counter("abb")
|> from a list | Count words or numbers | Counter([3, 1, 3, 2, 3]).most_common(1)[0]
|> dict(c) | Turn into a normal dict | dict(Counter("abca"))

## 2. defaultdict: no more "if key not in d"

@setup from collections import defaultdict
|> defaultdict(int) | Missing keys start at 0: perfect for counting | d = defaultdict(int); d["x"] += 1; d["x"] += 1
|> defaultdict(list) | Missing keys start as []: perfect for grouping | g = defaultdict(list); g["even"].append(2); g["odd"].append(1)
|> defaultdict(set) | Missing keys start as an empty set | g = defaultdict(set); g[1].add(2); g[1].add(2)
|> graph as adjacency list | defaultdict(list) for edges | g = defaultdict(list); [g[u].append(v) or g[v].append(u) for u, v in [(0, 1), (0, 2)]]; g = dict(g)
|> reading creates the key | Even a read adds the key | d = defaultdict(int); x = d["new"]

## 3. deque: fast queue and stack

A **deque** (double-ended queue) adds and removes at **both ends in O(1)**. A list is O(n) at the front. Use deque for BFS and sliding windows.

@setup from collections import deque
@setup q = deque([1, 2, 3])
|> append(x) | Add at the right end | q.append(4)
|> appendleft(x) | Add at the left end | q.appendleft(0)
|> pop() | Remove from the right | q.pop()
|> popleft() | Remove from the left: queue dequeue | q.popleft()
|> extend / extendleft | Add many (extendleft reverses their order) | q.extendleft([8, 9])
|> q[0], q[-1] | Peek at both ends | (q[0], q[-1])
|> rotate(k) | Rotate right by k (negative = left) | q.rotate(1)
|> deque(maxlen=n) | Keeps only the last n items | w = deque(maxlen=2); w.extend([1, 2, 3])
|> empty check | An empty deque is falsy | bool(deque())
|> popleft on empty | Error | deque().popleft()

## 4. namedtuple and OrderedDict

@setup from collections import namedtuple, OrderedDict
|> namedtuple | A tuple with named fields | P = namedtuple("P", "x y"); p = P(3, 4); r = (p.x, p[1])
|> OrderedDict.move_to_end | Move a key to the end (LRU cache trick) | o = OrderedDict(a=1, b=2, c=3); o.move_to_end("a"); r = list(o)
|> popitem(last=False) | Remove the oldest key | o = OrderedDict(a=1, b=2); r = o.popitem(last=False)

## 5. heapq: always get the smallest fast

`heapq` turns a **list** into a **min-heap**: `h[0]` is always the smallest. Push and pop are O(log n). For a max-heap, push negative numbers.

@setup import heapq
@setup h = [5, 1, 8, 3]
|> heapify(list) | Rearrange a list into a heap in O(n) | heapq.heapify(h)
|> heappush(h, x) | Add x | heapq.heapify(h); heapq.heappush(h, 0)
|> heappop(h) | Remove and return the smallest | heapq.heapify(h); r = heapq.heappop(h)
|> h[0] | Peek at the smallest | heapq.heapify(h); r = h[0]
|> heappushpop(h, x) | Push x, then pop the smallest (fast) | heapq.heapify(h); r = heapq.heappushpop(h, 2)
|> heapreplace(h, x) | Pop the smallest, then push x | heapq.heapify(h); r = heapq.heapreplace(h, 9)
|> nlargest(k, it) | The k largest, biggest first | heapq.nlargest(2, h)
|> nsmallest(k, it) | The k smallest | heapq.nsmallest(2, h)
|> nlargest with key | Top k by a rule | heapq.nlargest(1, ["aa", "b", "cccc"], key=len)
|> max-heap trick | Store -x, negate when popping | m = []; [heapq.heappush(m, -x) for x in h]; r = -heapq.heappop(m)
|> heap of tuples | Ordered by the first item, then the second | t = [(3, "c"), (1, "a")]; heapq.heapify(t); r = t[0]
|> merge sorted lists | heapq.merge | list(heapq.merge([1, 4], [2, 3]))

## 6. bisect: binary search on a sorted list

@setup import bisect
@setup a = [1, 3, 3, 3, 7, 9]
|> bisect_left(a, x) | First index where x could go (index of the first x) | bisect.bisect_left(a, 3)
|> bisect_right(a, x) | Index after the last x | bisect.bisect_right(a, 3)
|> count of x | right − left | bisect.bisect_right(a, 3) - bisect.bisect_left(a, 3)
|> is x present? | Check the index found | (lambda i: i < len(a) and a[i] == 7)(bisect.bisect_left(a, 7))
|> numbers < x | bisect_left gives how many are smaller | bisect.bisect_left(a, 7)
|> insort(a, x) | Insert and keep the list sorted | bisect.insort(a, 5)

## 7. itertools: combinations without writing loops

@setup from itertools import permutations, combinations, combinations_with_replacement, product, accumulate, groupby, chain, count, islice
|> permutations(it) | Every ordering | ["".join(p) for p in permutations("abc")]
|> permutations(it, r) | Orderings of length r | list(permutations([1, 2, 3], 2))
|> combinations(it, r) | Choose r, order doesn't matter | list(combinations([1, 2, 3], 2))
|> combinations_with_replacement | Items may repeat | list(combinations_with_replacement("ab", 2))
|> product(a, b) | Every pair: a nested loop | list(product([0, 1], "xy"))
|> product(repeat=n) | All n-digit binary strings | ["".join(p) for p in product("01", repeat=2)]
|> all subsets | combinations of every size | [list(c) for r in range(3) for c in combinations([1, 2], r)]
|> accumulate(it) | Running totals: a prefix sum | list(accumulate([3, 1, 4, 1]))
|> accumulate(it, func) | Running max | list(accumulate([3, 1, 4, 1, 5], max))
|> groupby(it) | Groups of equal neighbours: run-length encoding | "".join(f"{k}{len(list(g))}" for k, g in groupby("aaabccdd"))
|> chain(a, b) | Join iterables | list(chain([1, 2], [3]))
|> count + islice | Infinite counter, take the first n | list(islice(count(10, 5), 3))

## 8. functools

@setup from functools import lru_cache, cache, reduce, cmp_to_key
|> reduce(f, it) | Fold a list into one value | reduce(lambda x, y: x * y, [1, 2, 3, 4])
|> cmp_to_key | Sort with a compare function: "largest number" problem | "".join(sorted(["3", "30", "34", "5", "9"], key=cmp_to_key(lambda a, b: -1 if a + b > b + a else 1)))
|> @lru_cache / @cache | Remember results of a function: instant memoisation | f = cache(lambda n: n); r = f(5)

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

@setup import string, sys
|> string.ascii_lowercase | 'abc...z' | string.ascii_lowercase
|> string.ascii_uppercase | 'ABC...Z' | string.ascii_uppercase[:5]
|> string.digits | '0123456789' | string.digits
|> string.punctuation | All punctuation characters | len(string.punctuation)
|> sys.maxsize | Largest normal int index (ints themselves have no limit) | sys.maxsize
|> sys.setrecursionlimit(n) | Allow deeper recursion (default about 1000) | sys.getrecursionlimit() >= 1000
|> sys.stdin.readline | Faster input for very big inputs | callable(sys.stdin.readline)
