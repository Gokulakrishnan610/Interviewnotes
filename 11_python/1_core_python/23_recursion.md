# 23 – Recursion

A recursive function **calls itself on a smaller problem**. Every recursive function needs:
1. A **base case** that returns without recursing.
2. A **recursive case** that moves towards the base case.

## How the call stack works

```mermaid
flowchart TD
    A["fact(4) = 4 × fact(3)"] --> B["fact(3) = 3 × fact(2)"]
    B --> C["fact(2) = 2 × fact(1)"]
    C --> D["fact(1) = 1 (base case)"]
    D -. "returns 1" .-> C
    C -. "returns 2" .-> B
    B -. "returns 6" .-> A
    A -. "returns 24" .-> R[answer 24]
```

Each call waits on the stack until the call below it returns. Python allows about **1000** nested calls by default; deeper recursion raises `RecursionError` (raise the limit with `sys.setrecursionlimit`, or write a loop).

```python
def fact(n):
    if n <= 1:
        return 1
    return n * fact(n - 1)

def show(n, depth=0):
    print("  " * depth + f"fact({n})")
    if n > 1:
        show(n - 1, depth + 1)

print(fact(5))
show(3)
```

Output:

```text
120
fact(3)
  fact(2)
    fact(1)
```

## Classic recursion problems

```python
def power(a, b):                 # a^b in O(log b): halve the exponent
    if b == 0:
        return 1
    half = power(a, b // 2)
    return half * half if b % 2 == 0 else half * half * a

def sum_list(a):
    return 0 if not a else a[0] + sum_list(a[1:])

def reverse(s):
    return s if len(s) <= 1 else reverse(s[1:]) + s[0]

def is_pal(s):
    if len(s) <= 1:
        return True
    return s[0] == s[-1] and is_pal(s[1:-1])

def count_digits(n):
    return 1 if n < 10 else 1 + count_digits(n // 10)

def gcd(a, b):
    return a if b == 0 else gcd(b, a % b)

def binary(n):
    return str(n) if n < 2 else binary(n // 2) + str(n % 2)

print(power(2, 30), sum_list([1, 2, 3, 4]), reverse("zoho"), is_pal("racecar"))
print(count_digits(98765), gcd(84, 36), binary(13))
```

Output:

```text
1073741824 10 ohoz True
5 12 1101
```

## Fibonacci: why plain recursion is slow

```python
calls = 0
def fib(n):
    global calls
    calls += 1
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(20), calls)

memo = {}
def fib_memo(n):
    if n < 2:
        return n
    if n not in memo:
        memo[n] = fib_memo(n - 1) + fib_memo(n - 2)
    return memo[n]

print(fib_memo(90))
```

Output:

```text
6765 21891
2880067194370816120
```

Plain `fib(20)` makes 21,891 calls because it solves the same sub-problems again and again. Remembering answers (**memoisation**) makes it O(n). See [dynamic programming](../2_dsa_patterns/14_dynamic_programming.md).

## Tower of Hanoi

```python
moves = []
def hanoi(n, src, helper, dst):
    if n == 0:
        return
    hanoi(n - 1, src, dst, helper)        # move n-1 out of the way
    moves.append(f"{n}: {src}->{dst}")    # move the biggest disc
    hanoi(n - 1, helper, src, dst)        # put n-1 back on top

hanoi(3, "A", "B", "C")
print(len(moves))
print(*moves, sep="\n")
```

Output:

```text
7
1: A->C
2: A->B
1: C->B
3: A->C
1: B->A
2: B->C
1: A->C
```

n discs need 2ⁿ − 1 moves.

## Generating all options (backtracking preview)

```python
def subsets(a, i, cur, out):
    if i == len(a):
        out.append(cur[:])                 # save a copy
        return
    cur.append(a[i])                       # take a[i]
    subsets(a, i + 1, cur, out)
    cur.pop()                              # undo
    subsets(a, i + 1, cur, out)            # skip a[i]

def permutations(s, chosen=""):
    if not s:
        print(chosen, end=" ")
        return
    for i in range(len(s)):
        permutations(s[:i] + s[i + 1:], chosen + s[i])

out = []
subsets([1, 2, 3], 0, [], out)
print(out)
permutations("abc")
print()
```

Output:

```text
[[1, 2, 3], [1, 2], [1, 3], [1], [2, 3], [2], [3], []]
abc acb bac bca cab cba
```

Full step-by-step pictures are on the [backtracking page](../2_dsa_patterns/11_backtracking.md).

## Flatten a nested list

```python
def flatten(x):
    out = []
    for item in x:
        if isinstance(item, list):
            out.extend(flatten(item))      # recurse into inner lists
        else:
            out.append(item)
    return out

print(flatten([1, [2, [3, [4]], 5], [[6]]]))
```

Output:

```text
[1, 2, 3, 4, 5, 6]
```

## Recursion vs loops
- Recursion is natural for **trees, nested data, divide and conquer, and backtracking**.
- A loop is better for simple repetition: no stack limit and less overhead.
- Any recursion can be rewritten with a loop and your own stack.

## Try yourself
1. Print all binary strings of length n.
2. Count the ways to climb n stairs taking 1 or 2 steps (then memoise it).
3. Check whether an array is sorted, recursively.
