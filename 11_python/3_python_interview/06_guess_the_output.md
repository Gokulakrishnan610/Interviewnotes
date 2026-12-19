# 06 – Guess the Output

Cover the answer, guess, then check. Every answer was produced by running the snippet on Python 3.12.

**1.**

```python
print(7 // 2, -7 // 2, 7 % 3, -7 % 3, 7 / 2, 2 ** -1)
```

Output:

```text
3 -4 1 2 3.5 0.5
```

`//` rounds **down** (towards −∞), and `%` takes the sign of the divisor. Java gives `-3` and `-1` here.

**2.**

```python
print(round(2.5), round(3.5), round(2.675, 2), int(-3.9))
```

Output:

```text
2 4 2.67 -3
```

`round` uses **banker's rounding** (to the even number) for halves, and 2.675 is really stored as 2.67499999…. `int()` cuts towards 0.

**3.**

```python
print(True + True, True * 10, sum([True, False, True]), 1 == 1.0 == True)
```

Output:

```text
2 10 2 True
```

`bool` is a subclass of `int`: `True == 1`.

**4.**

```python
d = {1: "a", 1.0: "b", True: "c"}
print(d)
```

Output:

```text
{1: 'c'}
```

`1`, `1.0` and `True` are equal with the same hash, so they are the **same key**. The first key is kept; the value is the last one.

**5.**

```python
a = [1, 2, 3]
b = a
a = a + [4]
print(b)
c = [1, 2, 3]
d = c
c += [4]
print(d)
```

Output:

```text
[1, 2, 3]
[1, 2, 3, 4]
```

`a + [4]` makes a **new** list; `+=` on a list **extends it in place**.

**6.**

```python
t = (1, [2, 3])
try:
    t[1] += [4]
except TypeError as e:
    print("TypeError:", e)
print(t)
```

Output:

```text
TypeError: 'tuple' object does not support item assignment
(1, [2, 3, 4])
```

The famous one: the list **is** extended in place, and **then** storing it back into the tuple fails.

**7.**

```python
print("abc" * 0, [0] * 3, "-".join("abc"), "a,b,,c".split(","), "  a  b ".split())
```

Output:

```text
 [0, 0, 0] a-b-c ['a', 'b', '', 'c'] ['a', 'b']
```

**8.**

```python
s = "python"
print(s[::-1], s[-3:], s[1:4], s[::2], s[10:], s[-100:2])
```

Output:

```text
nohtyp hon yth pto  py
```

Slices never raise `IndexError`; out-of-range ends are clipped.

**9.**

```python
a = [3, 1, 2]
b = a.sort()
print(a, b, sorted("bca"), sorted([3, 1, 2], reverse=True))
```

Output:

```text
[1, 2, 3] None ['a', 'b', 'c'] [3, 2, 1]
```

**10.**

```python
x = 10
def f():
    print(x)
x = 20
f()
```

Output:

```text
20
```

The name is looked up when the function **runs**, not when it is defined.

**11.**

```python
def f(a, lst=[]):
    lst.append(a)
    return len(lst)

print(f(1), f(2), f(3, []), f(4))
```

Output:

```text
1 2 1 3
```

**12.**

```python
print(bool([]), bool([0]), bool(""), bool(" "), bool(0.0), bool(None), bool({}))
```

Output:

```text
False True False True False False False
```

**13.**

```python
print(0 or "default", "" or [] or 0, 5 and 7, 0 and 7, None or None)
```

Output:

```text
default 0 7 0 None
```

`or` returns the first truthy value (or the last one); `and` returns the first falsy value (or the last one).

**14.**

```python
for i in range(3):
    pass
print(i)
nums = [x for x in range(3)]
try:
    print(x)
except NameError as e:
    print("NameError:", e)
```

Output:

```text
2
NameError: name 'x' is not defined
```

A `for` loop variable survives the loop; a comprehension's variable doesn't.

**15.**

```python
for i in range(3):
    if i == 5:
        break
else:
    print("no break")
while False:
    pass
else:
    print("while else")
```

Output:

```text
no break
while else
```

A loop's `else` runs when the loop finishes **without `break`**.

**16.**

```python
def f():
    try:
        return "try"
    finally:
        print("finally runs first")

print(f())

def g():
    try:
        return 1
    finally:
        return 2

print(g())
```

Output:

```text
finally runs first
try
2
```

A `return` in `finally` overrides the one in `try`.

**17.**

```python
a = [1, 2, 3, 4]
for x in a:
    if x % 2 == 0:
        a.remove(x)
print(a)
b = [2, 4, 6]
for x in b:
    b.remove(x)
print(b)
```

Output:

```text
[1, 3]
[4]
```

Removing while looping skips items. Loop over a copy (`for x in a[:]`) or build a new list.

**18.**

```python
print(list(zip([1, 2, 3], "ab")), dict(zip("abc", range(3))), list(enumerate("hi", start=1)))
```

Output:

```text
[(1, 'a'), (2, 'b')] {'a': 0, 'b': 1, 'c': 2} [(1, 'h'), (2, 'i')]
```

`zip` stops at the shortest input.

**19.**

```python
g = (x * 2 for x in range(3))
print(list(g), list(g), sum(range(5)), max("apple"), min([3, 1], key=lambda v: -v))
```

Output:

```text
[0, 2, 4] [] 10 p 3
```

A generator can be used only **once**.

**20.**

```python
a, *b, c = range(5)
x, y = y, x = 1, 2
print(a, b, c, x, y)
```

Output:

```text
0 [1, 2, 3] 4 2 1
```

Chained assignment assigns left to right: first `x, y = (1, 2)`, then `y, x = (1, 2)`.

**21.**

```python
print(1 < 2 < 3, 1 < 3 < 2, 3 > 2 == 2, (3 > 2) == 2)
```

Output:

```text
True False True False
```

Chained comparisons: `3 > 2 == 2` means `3 > 2 and 2 == 2`.

**22.**

```python
print(type(1 / 1), 10 ** 20 + 1, 0.1 * 3, int("101", 2), hex(255), ord("a"), chr(66))
```

Output:

```text
<class 'float'> 100000000000000000001 0.30000000000000004 5 0xff 97 B
```

**23.**

```python
class A:
    items = []
    def add(self, x):
        self.items.append(x)

a, b = A(), A()
a.add(1)
b.add(2)
print(a.items, b.items, A.items)
```

Output:

```text
[1, 2] [1, 2] [1, 2]
```

A mutable **class** variable is shared by every object. Create it in `__init__` instead.

**24.**

```python
s = {1, 2, 3}
s.add(2)
print(len(s), {1, 2} | {2, 3}, {1, 2} & {2, 3}, {1, 2} - {2, 3}, {1, 2} ^ {2, 3}, type({}))
```

Output:

```text
3 {1, 2, 3} {2} {1} {1, 3} <class 'dict'>
```

`{}` is an empty **dict**; use `set()` for an empty set.

**25.**

```python
print("%d-%s" % (5, "x"), "{1}{0}".format("a", "b"), f"{'yes' if 3 > 2 else 'no'}", "Zoho".center(8, "*"))
```

Output:

```text
5-x ba yes **Zoho**
```
