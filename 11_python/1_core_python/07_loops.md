# 07 – Loops: for, while, break, continue, else

## for loops go over items
A Python `for` loop walks through **any iterable**: a range, list, string, tuple, set or dict. There is no `for (i = 0; i < n; i++)`; you use `range` instead.

```python
for i in range(5):            # 0 1 2 3 4
    print(i, end=" ")
print()
for i in range(2, 11, 2):     # 2 4 6 8 10
    print(i, end=" ")
print()
for i in range(5, 0, -1):     # 5 4 3 2 1 (counting down)
    print(i, end=" ")
print()
for ch in "zoho":             # each character
    print(ch, end="-")
print()
```

Output:

```text
0 1 2 3 4
2 4 6 8 10
5 4 3 2 1
z-o-h-o-
```

## Index, value, or both?

```python
a = [10, 20, 30]
for x in a:                       # value only (most common)
    print(x, end=" ")
print()
for i in range(len(a)):           # index only: when you need a[i + 1], a[i - 1]
    print(i, a[i], end=" | ")
print()
for i, x in enumerate(a):         # both
    print(f"{i}:{x}", end=" ")
print()
for i in range(len(a) - 1, -1, -1):   # backwards by index
    print(a[i], end=" ")
print()
```

Output:

```text
10 20 30
0 10 | 1 20 | 2 30 |
0:10 1:20 2:30
30 20 10
```

## while loops
Use `while` when you **don't know how many times** the loop will run, for example while a number still has digits.

```python
n = int(input())
digits = 0
total = 0
while n > 0:
    total += n % 10      # last digit
    n //= 10             # drop the last digit
    digits += 1
print(digits, total)
```

Input:

```input
90517
```

Output:

```text
5 22
```

## break and continue

```python
for i in range(1, 10):
    if i == 3:
        continue          # skip the rest of this round
    if i == 7:
        break             # leave the loop completely
    print(i, end=" ")
print()
```

Output:

```text
1 2 4 5 6
```

## for ... else and while ... else
The `else` block runs **only if the loop finished without `break`**. Perfect for "search, and report if not found".

```python
n = 29
for i in range(2, n):
    if n % i == 0:
        print(n, "is not prime, divisible by", i)
        break
else:
    print(n, "is prime")      # no divisor was found
```

Output:

```text
29 is prime
```

## Nested loops

```python
for i in range(1, 4):
    for j in range(1, 4):
        print(i * j, end="\t")
    print()                   # new line after each row
```

Output:

```text
1	2	3
2	4	6
3	6	9
```

**Breaking out of two loops:** `break` leaves only the inner loop. Use a flag, or put the loops in a function and `return`.

## Loop over a dict and two lists

```python
marks = {"anu": 95, "ravi": 82}
for name, m in marks.items():
    print(name, m)
names = ["x", "y", "z"]
scores = [1, 2, 3]
for n, s in zip(names, scores):
    print(n, s, end="; ")
print()
```

Output:

```text
anu 95
ravi 82
x 1; y 2; z 3;
```

## Classic loop programs

```python
n = 10
# factorial
fact = 1
for i in range(1, 6):
    fact *= i
print("5! =", fact)
# Fibonacci: first n terms
a, b = 0, 1
for _ in range(n):            # _ means "I don't use this variable"
    print(a, end=" ")
    a, b = b, a + b
print()
# sum of 1..n
print(sum(range(1, n + 1)), n * (n + 1) // 2)
```

Output:

```text
5! = 120
0 1 1 2 3 5 8 13 21 34
55 55
```

## Common mistakes
- **Changing a list while looping over it** skips items. Loop over a copy (`for x in a[:]`) or build a new list.
- `range(1, n)` stops at `n - 1`. For 1 to n, write `range(1, n + 1)`.
- Changing the loop variable inside a `for` doesn't affect the next round: `range` hands out the next value anyway. Use `while` if you need to jump.

## Try yourself
1. Print the multiplication table of n up to 10.
2. Count how many numbers between 1 and 100 are divisible by 3 or 5.
3. Read a number and print its digits in reverse order, one per line.
