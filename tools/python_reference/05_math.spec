@out 11_python/1_core_python/05_math_and_numbers.md
# 05 – Numbers and the math Module

## How Python numbers work
- `int` has **no size limit**: `2 ** 100` just works. No overflow like Java's `int`.
- `float` is a 64-bit decimal number, so it is **not exact**: `0.1 + 0.2` is not exactly `0.3`.
- `/` always gives a float. `//` is **floor division** (rounds down, towards minus infinity). `%` takes the sign of the **divisor**.

```mermaid
flowchart LR
    A["17 / 5 = 3.4"] --- B["17 // 5 = 3"] --- C["17 % 5 = 2"]
    D["-17 // 5 = -4 (rounds down)"] --- E["-17 % 5 = 3"]
```

## 1. Arithmetic operators

|> + - * | Add, subtract, multiply | [7 + 2, 7 - 2, 7 * 2]
|> / | True division: always a float | 7 / 2
|> / | Even when it divides evenly | 8 / 2
|> // | Floor division: whole number part, rounded down | 7 // 2
|> // with negatives | Rounds **down**, not towards 0 (Java's -7 / 2 is -3) | -7 // 2
|> % | Remainder. Use it for "is even", "last digit", wrapping around | [7 % 2, 1234 % 10]
|> % with negatives | The result has the sign of the divisor | [-7 % 3, 7 % -3]
|> ** | Power | 2 ** 10
|> ** 0.5 | Square root (gives a float) | 16 ** 0.5
|> int is unlimited | No overflow, ever | 2 ** 100
|> float is not exact | Never compare floats with == | 0.1 + 0.2
|> float is not exact | Compare with a tolerance instead | abs((0.1 + 0.2) - 0.3) < 1e-9

## 2. Digits of a number

@setup n = 4729
|> n % 10 | The last digit | n % 10
|> n // 10 | Remove the last digit | n // 10
|> len(str(n)) | Number of digits (the easy way) | len(str(n))
|> sum of digits | Turn into a string, add each digit back as int | sum(int(d) for d in str(n))
|> reverse | Reverse by slicing the string | int(str(n)[::-1])
|> digits as a list | Each digit as an int | [int(d) for d in str(n)]

## 3. The math module

Use `import math` first.

@setup import math
|> math.sqrt(x) | Square root as a float | math.sqrt(49)
|> math.isqrt(n) | Whole-number square root (rounded down). Exact even for huge numbers. Use it for prime checks | math.isqrt(50)
|> math.ceil(x) | Round **up** to a whole number | math.ceil(4.1)
|> math.floor(x) | Round **down** | math.floor(4.9)
|> math.floor on negatives | Down means towards minus infinity | math.floor(-4.1)
|> math.trunc(x) | Cut off the decimals (towards 0) | math.trunc(-4.9)
|> math.gcd(a, b) | Greatest common divisor | math.gcd(12, 18)
|> math.gcd(*nums) | GCD of many numbers (Python 3.9+) | math.gcd(12, 18, 30)
|> math.lcm(a, b) | Least common multiple (Python 3.9+) | math.lcm(4, 6)
|> math.factorial(n) | n! | math.factorial(5)
|> math.comb(n, k) | Ways to choose k from n (nCr) | math.comb(5, 2)
|> math.perm(n, k) | Ordered arrangements (nPr) | math.perm(5, 2)
|> math.pow(a, b) | Power as a **float** (use ** for exact ints) | math.pow(2, 3)
|> math.prod(iterable) | Multiply all items | math.prod([2, 3, 4])
|> math.fsum(iterable) | Accurate float sum | math.fsum([0.1] * 10)
|> math.log(x) | Natural log (base e) | round(math.log(math.e), 3)
|> math.log(x, base) | Log in any base | math.log(8, 2)
|> math.log2(x), math.log10(x) | Base 2, base 10 | [math.log2(1024), math.log10(1000)]
|> math.pi, math.e | Constants | round(math.pi, 5)
|> math.inf | Infinity, same as float("inf") | math.inf > 10 ** 100
|> math.hypot(x, y) | sqrt(x² + y²): distance | math.hypot(3, 4)
|> math.isclose(a, b) | Safe float comparison | math.isclose(0.1 + 0.2, 0.3)
|> math.dist(p, q) | Distance between two points | math.dist((0, 0), (3, 4))
|> math.sin, cos, radians | Trigonometry works in radians | round(math.sin(math.radians(30)), 2)

## 4. Useful number tricks

|> max int idea | Start a minimum search with infinity | min(float("inf"), 5)
|> swap | Swap without a temp variable | (lambda a, b: (b, a))(1, 2)
|> even / odd | n % 2 == 0 means even | [n % 2 == 0 for n in (4, 7)]
|> ceil division | Round up a // b without math | -(-7 // 2)
|> int to binary and back | bin() and int(s, 2) | int(bin(13)[2:], 2)
|> count set bits | Number of 1s in binary | bin(13).count("1")
|> number of digits in base b | Repeated division, or len of the string | len(str(10 ** 5))
|> chained comparison | 1 < x < 10 works like math | 1 < 5 < 10
|> underscore in numbers | Readable big numbers | 1_000_000 + 1
|> scientific notation | 1e9 is a float | [1e9, int(1e9)]
|> integer square check | math.isqrt(n) ** 2 == n | [__import__("math").isqrt(n) ** 2 == n for n in (49, 50)]

## 5. Number problems you will need

```python
import math

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, math.isqrt(n) + 1):   # only check up to the square root
        if n % i == 0:
            return False
    return True

print([x for x in range(1, 30) if is_prime(x)])
print(math.gcd(84, 36), math.lcm(84, 36))
print(sum(int(d) for d in str(98765)))
```

Output:

```text
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
12 252
35
```

**Why only up to the square root?** If `n = a × b` and both were bigger than √n, then `a × b` would be bigger than `n`. So one factor is always ≤ √n.
