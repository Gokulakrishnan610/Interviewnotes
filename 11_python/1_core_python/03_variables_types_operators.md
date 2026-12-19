# 03 – Variables, Data Types and Operators

## Variables
A variable is a **name that points to a value**. No type is declared: the type belongs to the value, and the same name can later point to a value of another type.

```python
x = 10          # x points to an int
x = "ten"       # now to a str: allowed (dynamic typing)
a, b, c = 1, 2, 3      # several at once
p = q = 0              # same value to both
a, b = b, a            # swap without a temp variable
print(x, a, b, c, p, q)
```

Output:

```text
ten 2 1 3 0 0
```

**Naming rules:** letters, digits and `_`; can't start with a digit; case-sensitive (`count` and `Count` are different). Convention: `snake_case` for variables and functions, `CapWords` for classes, `UPPER_CASE` for constants.

## Data types

| Type | Example | Mutable? | Notes |
|---|---|---|---|
| `int` | `42`, `-7`, `10**20` | No | No size limit |
| `float` | `3.14`, `1e9` | No | 64-bit, not exact |
| `complex` | `2 + 3j` | No | Rarely used |
| `bool` | `True`, `False` | No | A kind of int: `True + True == 2` |
| `str` | `"zoho"`, `'a'` | No | No separate char type |
| `NoneType` | `None` | No | "no value" |
| `list` | `[1, 2, 3]` | **Yes** | Ordered, allows duplicates |
| `tuple` | `(1, 2)` | No | Ordered, fixed |
| `set` | `{1, 2}` | **Yes** | Unique items, no order |
| `dict` | `{"a": 1}` | **Yes** | Key → value |

```python
values = [42, 3.5, True, "hi", None, [1], (1,), {1}, {"a": 1}]
for v in values:
    print(type(v).__name__, end=" ")
print()
print(True + True, 10 / 4, 10 // 4, 2 ** 64)
```

Output:

```text
int float bool str NoneType list tuple set dict
2 2.5 2 18446744073709551616
```

## Mutable vs immutable
- **Immutable** (int, float, str, tuple, bool): the value can never change. "Changing" it creates a **new** object.
- **Mutable** (list, dict, set): the same object can be changed in place, and **every name pointing to it sees the change**.

```python
s = "hi"
t = s
s = s + "!"          # a NEW string; t still points to the old one
print(s, t)

a = [1, 2]
b = a                # b and a point to the SAME list
a.append(3)
print(a, b)
```

Output:

```text
hi! hi
[1, 2, 3] [1, 2, 3]
```

## Type conversion

```python
print(int("42") + 1, int(3.99), int(-3.99))   # int() cuts towards 0
print(float("2.5") * 2, str(10) + "0")
print(int("101", 2), bin(5), ord("A"), chr(66))
print(bool(0), bool("0"), bool([]), bool([0]))
print(list("abc"), tuple([1, 2]), set("aab") == {"a", "b"})
```

Output:

```text
43 3 -3
5.0 100
5 0b101 65 B
False True False True
['a', 'b', 'c'] (1, 2) True
```

## Operators

### Arithmetic

| Operator | Meaning | `17 ? 5` |
|---|---|---|
| `+` `-` `*` | add, subtract, multiply | 22, 12, 85 |
| `/` | true division (always float) | 3.4 |
| `//` | floor division (rounds **down**) | 3 |
| `%` | remainder | 2 |
| `**` | power | 1419857 |

**Different from Java:** `-17 // 5` is `-4` in Python (rounds down) but `-3` in Java (towards 0). `-17 % 5` is `3` in Python but `-2` in Java.

### Comparison and logical
`==  !=  <  >  <=  >=` give `True` / `False`. Comparisons can be **chained**: `1 < x < 10` means `1 < x and x < 10`.

Logical operators are words: `and`, `or`, `not`. They **short-circuit**: `x != 0 and 10 / x > 2` never divides by zero.

`and` / `or` return one of their **operands**, not just True or False:

```python
print(0 or 5, 3 or 5, 0 and 5, 3 and 5)
name = "" or "Guest"          # a common default-value trick
print(name)
x = 7
print(1 < x < 10, not x > 5)
```

Output:

```text
5 3 0 5
Guest
True False
```

### Assignment operators
`+=  -=  *=  /=  //=  %=  **=`. Python has **no `++` or `--`**: write `i += 1`. (`++i` is just `+(+i)`, which does nothing.)

### Identity and membership
- `is` / `is not`: are these the **same object**? Use only for `None`: `if x is None`.
- `in` / `not in`: is this item inside? Works for strings, lists, tuples, sets, dict keys.

```python
a = [1, 2]
b = [1, 2]
print(a == b, a is b)          # equal values, different objects
print("ell" in "hello", 3 in [1, 2], "k" in {"k": 1})
x = None
print(x is None)
```

Output:

```text
True False
True False True
True
```

### Operator precedence (highest first)
`**` → unary `-x` → `* / // %` → `+ -` → comparisons → `not` → `and` → `or`. When unsure, use brackets.

```python
print(2 + 3 * 4, (2 + 3) * 4, -2 ** 2, (-2) ** 2, 2 ** 3 ** 2)
```

Output:

```text
14 20 -4 4 512
```

`**` binds tighter than unary minus, and it groups right to left: `2 ** 3 ** 2` is `2 ** 9`.

## Try yourself
1. Read two numbers and print their sum, difference, product, `//`, `%` and `/`.
2. Predict `print(-7 // 2, -7 % 2, 7 // -2)` before running it. *(Answer: -4 1 -4)*
3. Swap two numbers read from input without a third variable.
