# 10 – Number Problems

Two ways to work with digits in Python:
- **Maths way:** `n % 10` (last digit) and `n //= 10` (drop it). Works in every language; interviewers like it.
- **String way:** `str(n)`, then index, slice or loop. Shorter; fine unless the question forbids it.

Both are shown below. Each program reads its number from input.

## 1. Reverse a number and check palindrome

```python
n = int(input())
original = n
rev = 0
while n > 0:
    rev = rev * 10 + n % 10     # push the last digit onto rev
    n //= 10
print(rev)
print("palindrome" if rev == original else "not palindrome")
print(str(original)[::-1] == str(original))   # string way
```

Input:

```input
12321
```

Output:

```text
12321
palindrome
True
```

| n | n % 10 | rev |
|---|---|---|
| 12321 | 1 | 1 |
| 1232 | 2 | 12 |
| 123 | 3 | 123 |
| 12 | 2 | 1232 |
| 1 | 1 | 12321 |

## 2. Armstrong number
A number equal to the sum of its digits, each raised to the **number of digits**: 153 = 1³ + 5³ + 3³.

```python
n = int(input())
k = len(str(n))
total = 0
temp = n
while temp > 0:
    total += (temp % 10) ** k
    temp //= 10
print("Armstrong" if total == n else "Not Armstrong")
print([x for x in range(1, 1000) if x == sum(int(d) ** len(str(x)) for d in str(x))])
```

Input:

```input
153
```

Output:

```text
Armstrong
[1, 2, 3, 4, 5, 6, 7, 8, 9, 153, 370, 371, 407]
```

## 3. Prime check and primes up to n

```python
def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:            # check divisors up to √n only
        if n % i == 0:
            return False
        i += 1
    return True

n = int(input())
print(is_prime(n))
print([x for x in range(2, 40) if is_prime(x)])
```

Input:

```input
97
```

Output:

```text
True
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
```

## 4. Sieve of Eratosthenes (all primes up to n, fast)
Cross out every multiple of each prime. What's left is prime. O(n log log n).

```python
n = int(input())
is_p = [True] * (n + 1)
is_p[0] = is_p[1] = False
for i in range(2, int(n ** 0.5) + 1):
    if is_p[i]:
        for j in range(i * i, n + 1, i):   # start at i*i: smaller multiples are already crossed
            is_p[j] = False
primes = [i for i in range(n + 1) if is_p[i]]
print(primes)
print(len(primes))
```

Input:

```input
50
```

Output:

```text
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
15
```

## 5. GCD and LCM (Euclid)
`gcd(a, b) = gcd(b, a % b)`, and `gcd(a, 0) = a`. `lcm = a × b // gcd`.

```python
import math

a, b = map(int, input().split())
x, y = a, b
while y:
    x, y = y, x % y
print("gcd", x, "lcm", a * b // x)
print(math.gcd(a, b), math.lcm(a, b))     # built-in (lcm needs 3.9+)
```

Input:

```input
84 36
```

Output:

```text
gcd 12 lcm 252
12 252
```

## 6. Perfect, strong and other special numbers

```python
import math

def divisors_sum(n):                  # proper divisors (not n itself)
    total = 1
    i = 2
    while i * i <= n:
        if n % i == 0:
            total += i
            if i != n // i:
                total += n // i
        i += 1
    return total if n > 1 else 0

def is_strong(n):                     # sum of factorials of digits == n
    return n == sum(math.factorial(int(d)) for d in str(n))

def is_neon(n):                       # sum of digits of n² == n
    return n == sum(int(d) for d in str(n * n))

def is_harshad(n):                    # divisible by the sum of its digits
    return n % sum(int(d) for d in str(n)) == 0

print("perfect:", [x for x in range(2, 10000) if divisors_sum(x) == x])
print("strong:", [x for x in range(1, 100000) if is_strong(x)])
print("neon:", [x for x in range(0, 100) if is_neon(x)])
print("harshad under 30:", [x for x in range(1, 30) if is_harshad(x)])
```

Output:

```text
perfect: [6, 28, 496, 8128]
strong: [1, 2, 145, 40585]
neon: [0, 1, 9]
harshad under 30: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 18, 20, 21, 24, 27]
```

## 7. Factors and prime factors

```python
n = int(input())
factors = [i for i in range(1, n + 1) if n % i == 0]
print(factors)
pf = []
d = 2
while d * d <= n:
    while n % d == 0:          # divide out d as many times as it fits
        pf.append(d)
        n //= d
    d += 1
if n > 1:
    pf.append(n)               # what's left is a prime
print(pf)
```

Input:

```input
360
```

Output:

```text
[1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 18, 20, 24, 30, 36, 40, 45, 60, 72, 90, 120, 180, 360]
[2, 2, 2, 3, 3, 5]
```

## 8. Base conversion

```python
n = int(input())
# decimal → binary by hand
bits = ""
x = n
while x > 0:
    bits = str(x % 2) + bits
    x //= 2
print(bits, bin(n)[2:])
# binary → decimal by hand
value = 0
for b in bits:
    value = value * 2 + int(b)
print(value, int(bits, 2))
# any base (2..36) by hand
digits = "0123456789ABCDEF"
def to_base(x, base):
    out = ""
    while x > 0:
        out = digits[x % base] + out
        x //= base
    return out or "0"
print(to_base(n, 16), to_base(n, 8), hex(n), oct(n))
```

Input:

```input
2026
```

Output:

```text
11111101010 11111101010
2026 2026
7EA 3752 0x7ea 0o3752
```

## 9. Fibonacci and factorial (iterative)

```python
n = int(input())
a, b = 0, 1
fib = []
for _ in range(n):
    fib.append(a)
    a, b = b, a + b
print(fib)
f = 1
for i in range(2, n + 1):
    f *= i
print(f"{n}! = {f}")
```

Input:

```input
12
```

Output:

```text
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
12! = 479001600
```

## 10. Sum of digits until one digit (digital root)

```python
n = int(input())
while n >= 10:
    n = sum(int(d) for d in str(n))
    print(n, end=" ")
print()
```

Input:

```input
98765
```

Output:

```text
35 8
```

Shortcut: for n > 0, the digital root is `1 + (n - 1) % 9`.

## Try yourself
1. Print all palindromic numbers between two inputs.
2. Check whether a number is a **spy number** (sum of digits = product of digits, e.g. 1124).
3. Find the next prime after n.
4. Count trailing zeros of n! *(Count factors of 5: n//5 + n//25 + …)*
