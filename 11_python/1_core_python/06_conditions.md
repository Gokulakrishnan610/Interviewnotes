# 06 – Conditions: if, elif, else, match

## if / elif / else

```mermaid
flowchart TD
    A{marks >= 90?} -- yes --> G1[Grade A]
    A -- no --> B{marks >= 75?}
    B -- yes --> G2[Grade B]
    B -- no --> C{marks >= 50?}
    C -- yes --> G3[Grade C]
    C -- no --> G4[Fail]
```

```python
marks = int(input())
if marks >= 90:
    grade = "A"
elif marks >= 75:          # checked only if the first condition was False
    grade = "B"
elif marks >= 50:
    grade = "C"
else:
    grade = "Fail"
print(grade)
```

Input:

```input
78
```

Output:

```text
B
```

**Only the first true branch runs.** Order the conditions from the most specific to the least.

## The one-line if (conditional expression)
`value_if_true if condition else value_if_false`, Python's version of `? :`.

```python
n = 7
print("even" if n % 2 == 0 else "odd")
big = 10 if n > 5 else 0
print(big)
```

Output:

```text
odd
10
```

## Truthy and falsy
Any value can be used as a condition. These are **False**: `0`, `0.0`, `""`, `[]`, `()`, `{}`, `set()`, `None`, `False`. Everything else is True.

```python
a = []
if not a:                  # the Pythonic "if the list is empty"
    print("empty list")
name = "GK"
if name:                   # "if the string is not empty"
    print("hello", name)
```

Output:

```text
empty list
hello GK
```

## Combining conditions

```python
year = int(input())
# leap year: divisible by 4, but not by 100 unless also by 400
if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print(year, "is a leap year")
else:
    print(year, "is not a leap year")
```

Input:

```input
1900
```

Output:

```text
1900 is not a leap year
```

## Nested conditions: largest of three

```python
a, b, c = map(int, input().split())
if a >= b:
    if a >= c:
        print(a)
    else:
        print(c)
else:
    if b >= c:
        print(b)
    else:
        print(c)
print(max(a, b, c))        # the easy way
```

Input:

```input
12 45 7
```

Output:

```text
45
45
```

## match / case (Python 3.10+)
Python's version of `switch`. `case _` is the default. No `break` is needed: only one case runs.

```python
op = "*"
a, b = 6, 3
match op:
    case "+":
        print(a + b)
    case "-":
        print(a - b)
    case "*" | "x":            # several values in one case
        print(a * b)
    case _:
        print("unknown operator")
```

Output:

```text
18
```

On Python 3.9 or older, use `if / elif`, or a dict of functions: `{"+": lambda: a + b}[op]()`.

## Common mistakes
- `if x = 5:` is a syntax error. Use `==` to compare.
- `if x == 1 or 2:` is **always true**: it means `(x == 1) or 2`. Write `if x in (1, 2):`.
- Comparing floats with `==`: use `abs(a - b) < 1e-9`.

## Try yourself
1. Read a character and print whether it is a vowel, consonant, digit or symbol.
2. Read three sides and print equilateral, isosceles, scalene or "not a triangle".
3. Read a number and print "Fizz" for multiples of 3, "Buzz" for 5, "FizzBuzz" for both.
