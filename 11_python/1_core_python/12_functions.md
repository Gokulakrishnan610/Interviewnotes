# 12 – Functions

## Defining and calling

```python
def add(a, b):
    """Return the sum of a and b."""     # docstring: shown by help(add)
    return a + b

def greet(name):
    print("Hello", name)                # no return → returns None

print(add(2, 3))
r = greet("GK")
print(r)
```

Output:

```text
5
Hello GK
None
```

## Returning several values
Python returns them as a **tuple**, which you unpack.

```python
def min_max(a):
    return min(a), max(a)

lo, hi = min_max([4, 9, 1, 7])
print(lo, hi)
print(min_max([3]))
```

Output:

```text
1 9
(3, 3)
```

## Kinds of parameters

```python
def power(base, exp=2):                  # default value
    return base ** exp

def total(*nums):                        # any number of positional args → a tuple
    return sum(nums)

def show(**info):                        # any number of keyword args → a dict
    return info

def describe(name, *, city="Chennai"):   # after *, arguments must be named
    return f"{name} from {city}"

print(power(5), power(2, 10), power(exp=3, base=2))
print(total(), total(1, 2, 3))
print(show(name="GK", age=22))
print(describe("GK"), describe("Anu", city="Madurai"))
nums = [4, 5, 6]
print(total(*nums))                      # * unpacks a list into separate arguments
```

Output:

```text
25 1024 8
0 6
{'name': 'GK', 'age': 22}
GK from Chennai Anu from Madurai
15
```

**Order of parameters:** normal → default → `*args` → keyword-only → `**kwargs`.

## The mutable default trap
A default value is created **once**, when the function is defined, not on every call.

```python
def add_item(x, bag=[]):         # WRONG: the same list is shared by every call
    bag.append(x)
    return bag

print(add_item(1), add_item(2))

def add_item_ok(x, bag=None):    # RIGHT: make a new list inside
    if bag is None:
        bag = []
    bag.append(x)
    return bag

print(add_item_ok(1), add_item_ok(2))
```

Output:

```text
[1, 2] [1, 2]
[1] [2]
```

## How arguments are passed
Python passes **references to objects** ("pass by object reference"):
- If the function **changes a mutable object** (list, dict), the caller sees the change.
- If it **reassigns** the parameter, or the object is immutable (int, str), the caller sees nothing.

```python
def change(nums, n):
    nums.append(99)       # changes the caller's list
    n = n + 1             # only changes the local name
    nums = [0]            # rebinding: the caller's list is not affected

a = [1, 2]
x = 5
change(a, x)
print(a, x)
```

Output:

```text
[1, 2, 99] 5
```

## Scope: local, global, nonlocal (LEGB)
Python looks for a name in this order: **L**ocal → **E**nclosing function → **G**lobal → **B**uilt-in.

```python
count = 0

def increment():
    global count          # without this, count += 1 raises UnboundLocalError
    count += 1

def outer():
    total = 0
    def inner():
        nonlocal total    # change the enclosing function's variable
        total += 5
    inner()
    inner()
    return total

increment()
increment()
print(count, outer())
```

Output:

```text
2 10
```

## Lambda functions
A **small anonymous function** written in one expression: `lambda arguments: expression`. Mostly used as a `key` for sorting, or with `map` / `filter`.

```python
square = lambda x: x * x
print(square(6))
students = [("anu", 91), ("ravi", 78), ("bala", 91)]
print(sorted(students, key=lambda s: (-s[1], s[0])))    # marks high→low, then name
print(list(map(lambda x: x * 2, [1, 2, 3])))
print(list(filter(lambda w: len(w) > 3, ["hi", "zoho", "python"])))
```

Output:

```text
36
[('anu', 91), ('bala', 91), ('ravi', 78)]
[2, 4, 6]
['zoho', 'python']
```

## Functions are objects
You can store functions in variables, lists and dicts, pass them to other functions and return them.

```python
def apply(f, values):
    return [f(v) for v in values]

ops = {"+": lambda a, b: a + b, "-": lambda a, b: a - b, "*": lambda a, b: a * b}
print(apply(abs, [-1, 2, -3]))
print(ops["*"](6, 7))

def make_multiplier(k):
    def mul(x):
        return x * k      # remembers k: a closure
    return mul

double = make_multiplier(2)
print(double(21))
```

Output:

```text
[1, 2, 3]
42
42
```

## Recursion basics
A function that calls itself, with a **base case** that stops it. More on the [recursion page](23_recursion.md).

```python
def fact(n):
    if n <= 1:            # base case
        return 1
    return n * fact(n - 1)

def sum_digits(n):
    return n if n < 10 else n % 10 + sum_digits(n // 10)

print(fact(6), sum_digits(9875))
```

Output:

```text
720 29
```

## Type hints (optional)
You can write the expected types. Python does **not** enforce them, but editors and tools use them.

```python
def area(width: float, height: float) -> float:
    return width * height

print(area(2.5, 4))
```

Output:

```text
10.0
```

## `if __name__ == "__main__":`
Code under this line runs only when the file is **run directly**, not when it is imported by another file. A clean way to structure exam solutions:

```python
def solve(a):
    return sum(a)

def main():
    a = [1, 2, 3]
    print(solve(a))

if __name__ == "__main__":
    main()
```

Output:

```text
6
```

## Try yourself
1. Write `is_palindrome(s)` and use it to print all palindromic words in a sentence.
2. Write `count_vowels(s)` with a default argument `vowels="aeiou"`.
3. Write a function that takes any number of lists and returns their combined sum.
