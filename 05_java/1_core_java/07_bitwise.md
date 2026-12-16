# 07 – Bitwise Operators

## 1. Binary in one minute
Computers store numbers as 0s and 1s. Each place is worth double the one on its right.

```
place value:  8  4  2  1
     13    =  1  1  0  1   = 8 + 4 + 1
      6    =  0  1  1  0   = 4 + 2
```

**Decimal → binary:** divide by 2 repeatedly and read the remainders from bottom to top.

## 2. The operators (a = 5 → 101, b = 3 → 011)

| Operator | Rule | 5 and 3 |
|---|---|---|
| `&` AND | 1 only if both are 1 | `101 & 011 = 001` → 1 |
| `\|` OR | 1 if any one is 1 | `101 \| 011 = 111` → 7 |
| `^` XOR | 1 if they are **different** | `101 ^ 011 = 110` → 6 |
| `~` NOT | Flips every bit | `~5 = -6`, because `~n = -(n+1)` |
| `<<` left shift | Multiplies by 2 each shift | `5 << 1` → 10 |
| `>>` right shift | Divides by 2 each shift | `5 >> 1` → 2 |
| `>>>` | Right shift that fills with 0, even for negatives | |

```java
public class BitOps {
    public static void main(String[] args) {
        int a = 5, b = 3;
        System.out.println((a & b) + " " + (a | b) + " " + (a ^ b) + " " + (~a));
        System.out.println((a << 1) + " " + (a >> 1) + " " + (1 << 4));
        System.out.println(Integer.toBinaryString(13));
        System.out.println(Integer.parseInt("1101", 2));
    }
}
```

Output:

```text
1 7 6 -6
10 2 16
1101
13
```

Put brackets around bitwise expressions. `a & b == 0` means `a & (b == 0)`, which does not compile.

## 3. Must-know tricks

Bits are numbered from the right, starting at 0. `1 << i` is a number with only bit `i` on.

| Need | Trick |
|---|---|
| Is n odd? | `(n & 1) == 1` |
| Check bit i | `(n & (1 << i)) != 0` |
| Set bit i to 1 | `n \| (1 << i)` |
| Clear bit i to 0 | `n & ~(1 << i)` |
| Flip bit i | `n ^ (1 << i)` |
| Remove the lowest 1 | `n & (n - 1)` |
| Power of 2? | `n > 0 && (n & (n - 1)) == 0` |

**XOR rules:** `x ^ x = 0`, `x ^ 0 = x`, and the order does not matter. So pairs cancel out.

## Solved problem 1: count the 1 bits

`n & (n - 1)` removes one `1` each time, so count how many times you can do it.

```
13 = 1101 → 1100 → 1000 → 0000      3 steps, so 3 ones
```

```java
public class CountBits {
    public static void main(String[] args) {
        int n = 13, count = 0;
        while (n != 0) {
            n = n & (n - 1);
            count++;
        }
        System.out.println(count);
    }
}
```

Output:

```text
3
```

## Solved problem 2: the single number

**Problem:** every number appears twice except one. Find it.

**Idea:** XOR everything. The pairs become 0 and the single number remains.

```java
public class SingleNumber {
    public static void main(String[] args) {
        int[] a = {4, 1, 2, 1, 2};
        int x = 0;
        for (int n : a) {
            x = x ^ n;
        }
        System.out.println(x);
    }
}
```

Output:

```text
4
```

## Solved problem 3: decimal to binary by hand

```java
public class ToBinary {
    public static void main(String[] args) {
        int n = 13;                       // for n = 0, print "0" separately
        String bin = "";
        while (n > 0) {
            bin = (n % 2) + bin;          // add in front, so the order is reversed
            n = n / 2;
        }
        System.out.println(bin);
    }
}
```

Output:

```text
1101
```

## Solved problem 4: swap without a third variable using XOR

```java
public class XorSwap {
    public static void main(String[] args) {
        int a = 5, b = 9;
        a = a ^ b;
        b = a ^ b;      // (a ^ b) ^ b = a
        a = a ^ b;      // (a ^ b) ^ a = b
        System.out.println(a + " " + b);
    }
}
```

Output:

```text
9 5
```

## Try yourself
1. Check whether 64 is a power of 2.
2. Find the missing number in `{0, 1, 3}` using XOR. *(XOR all indexes 0..n with all values. Answer: 2)*
3. How many bits must change to turn 10 into 7? *(Count the 1s in `10 ^ 7`. Answer: 3)*
