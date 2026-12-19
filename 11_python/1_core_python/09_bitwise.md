# 09 – Bitwise Operators

| Operator | Name | Rule | `6 ? 3` (110 ? 011) |
|---|---|---|---|
| `&` | AND | 1 if both bits are 1 | `2` (010) |
| `\|` | OR | 1 if either bit is 1 | `7` (111) |
| `^` | XOR | 1 if the bits are **different** | `5` (101) |
| `~` | NOT | flips every bit: `~x == -x - 1` | `~6 == -7` |
| `<<` | left shift | `x << k` = x × 2ᵏ | `6 << 1 == 12` |
| `>>` | right shift | `x >> k` = x // 2ᵏ | `6 >> 1 == 3` |

```python
a, b = 6, 3
print(a & b, a | b, a ^ b, ~a, a << 2, a >> 1)
print(bin(a), bin(b), format(a ^ b, "04b"))
print(bin(13).count("1"))          # number of 1 bits
```

Output:

```text
2 7 5 -7 24 3
0b110 0b11 0101
3
```

## XOR: the most useful one
```python
# x ^ x = 0
# x ^ 0 = x
# order doesn't matter: a ^ b ^ a = b
```

So if every number appears **twice** except one, XOR-ing everything leaves the single one: pairs cancel to 0.

```python
n = int(input())
a = []
for i in range(n):
    c = int(input())
    a.append(c)
x = 0
for i in a:
    x = x ^ i
    print(x)          # the running XOR after each number
print("single:", x)
```

Input:

```input
5
4
1
2
1
2
```

Output:

```text
4
5
7
6
4
single: 4
```

Step by step: 4 → 4^1 = 5 → 5^2 = 7 → 7^1 = 6 → 6^2 = 4. The 1s and the 2s cancelled out.

## Bit tricks

| Task | Code | Why it works |
|---|---|---|
| Is n even? | `n & 1 == 0` | The last bit is the 1s place |
| Is bit k set? | `(n >> k) & 1` | Move bit k to the end |
| Set bit k | `n \| (1 << k)` | OR with a single 1 |
| Clear bit k | `n & ~(1 << k)` | AND with all 1s except bit k |
| Toggle bit k | `n ^ (1 << k)` | XOR flips |
| Is n a power of 2? | `n > 0 and n & (n - 1) == 0` | A power of 2 has one 1 bit; n − 1 flips it and everything below |
| Remove the lowest 1 bit | `n & (n - 1)` | |
| Lowest 1 bit alone | `n & -n` | |
| Count 1 bits | `bin(n).count("1")` or `n.bit_count()` (3.10+) | |
| Swap without temp | `a ^= b; b ^= a; a ^= b` | (In Python just write `a, b = b, a`) |

```python
n = 12                     # 1100
print(n & 1 == 0, (n >> 2) & 1, n | 1, n & ~(1 << 3), n ^ 1)
print([x for x in range(1, 40) if x & (x - 1) == 0])
print(n & (n - 1), n & -n)
```

Output:

```text
True 1 13 4 13
[1, 2, 4, 8, 16, 32]
8 4
```

## Counting bits by hand (Brian Kernighan)
Each `n &= n - 1` removes one 1 bit, so the loop runs once per 1 bit.

```python
n = int(input())
count = 0
while n:
    n &= n - 1
    count += 1
print(count)
```

Input:

```input
29
```

Output:

```text
4
```

(29 is `11101`.)

## All subsets with bits
Each number from 0 to 2ⁿ − 1 is a pattern of n bits: bit i says whether item i is taken.

```python
items = ["a", "b", "c"]
n = len(items)
for mask in range(1 << n):                 # 0 .. 7
    subset = [items[i] for i in range(n) if mask & (1 << i)]
    print(format(mask, "03b"), subset)
```

Output:

```text
000 []
001 ['a']
010 ['b']
011 ['a', 'b']
100 ['c']
101 ['a', 'c']
110 ['b', 'c']
111 ['a', 'b', 'c']
```

## Try yourself
1. Find the two numbers that appear once when all others appear twice. *(XOR all, then split by the lowest set bit.)*
2. Find the missing number in 0..n using XOR.
3. Reverse the bits of an 8-bit number: `00001101` → `10110000`.
