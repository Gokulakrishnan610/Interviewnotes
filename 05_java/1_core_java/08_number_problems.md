# 08 – Number Problems

Nearly all of these use one loop: **take the last digit, use it, remove it.**

```java
while (n > 0) {
    int digit = n % 10;    // take the last digit
    // use digit
    n = n / 10;            // remove it
}
```

## 1. Reverse a number and check for a palindrome

```
n = 123    rev = 0
digit 3 →  rev = 0*10 + 3 = 3       n = 12
digit 2 →  rev = 3*10 + 2 = 32      n = 1
digit 1 →  rev = 32*10 + 1 = 321    n = 0
```

```java
public class ReverseNumber {
    public static void main(String[] args) {
        int n = 1221;
        int original = n;          // keep a copy: n becomes 0 in the loop
        int rev = 0;
        while (n > 0) {
            rev = rev * 10 + n % 10;
            n = n / 10;
        }
        System.out.println(rev);
        System.out.println(rev == original ? "Palindrome" : "Not a palindrome");
    }
}
```

Output:

```text
1221
Palindrome
```

## 2. Armstrong number
Each digit raised to the number of digits must add up to the number. `153 = 1³ + 5³ + 3³`.

```java
public class Armstrong {
    public static void main(String[] args) {
        int n = 153;
        int digits = String.valueOf(n).length();
        int sum = 0;
        for (int t = n; t > 0; t = t / 10) {
            int d = t % 10;
            int power = 1;
            for (int i = 0; i < digits; i++) power *= d;
            sum += power;
        }
        System.out.println(sum == n);
    }
}
```

Output:

```text
true
```

## 3. Prime number
**Brute force:** try every number from 2 to n-1.
**Better:** stop at √n. Divisors come in pairs (36 = 4 × 9), and one of the pair is always ≤ √n.

```java
public class Prime {
    static boolean isPrime(int n) {
        if (n < 2) return false;               // 0 and 1 are not prime
        for (int i = 2; (long) i * i <= n; i++) {   // same as i <= √n
            if (n % i == 0) return false;
        }
        return true;
    }

    public static void main(String[] args) {
        for (int i = 1; i <= 30; i++) {
            if (isPrime(i)) System.out.print(i + " ");
        }
        System.out.println();
    }
}
```

Output:

```text
2 3 5 7 11 13 17 19 23 29
```

## 4. All primes up to n: Sieve of Eratosthenes
Start with all numbers marked as prime. For each prime, cross out its multiples.

```java
public class Sieve {
    public static void main(String[] args) {
        int n = 30;
        boolean[] notPrime = new boolean[n + 1];      // all false at the start
        for (int i = 2; i * i <= n; i++) {
            if (!notPrime[i]) {
                for (int j = i * i; j <= n; j += i) {
                    notPrime[j] = true;
                }
            }
        }
        for (int i = 2; i <= n; i++) {
            if (!notPrime[i]) System.out.print(i + " ");
        }
        System.out.println();
    }
}
```

Output:

```text
2 3 5 7 11 13 17 19 23 29
```

(Arrays are explained in file 11. Come back to this one after that.)

## 5. GCD and LCM
**Euclid's idea:** `gcd(a, b) = gcd(b, a % b)`, until b becomes 0.

```
gcd(48, 18) → gcd(18, 12) → gcd(12, 6) → gcd(6, 0) = 6
LCM = a * b / GCD = 48 * 18 / 6 = 144
```

```java
public class GcdLcm {
    public static void main(String[] args) {
        int a = 48, b = 18;
        int x = a, y = b;
        while (y != 0) {
            int r = x % y;
            x = y;
            y = r;
        }
        System.out.println("GCD = " + x);
        System.out.println("LCM = " + (a / x * b));   // divide first, to avoid overflow
    }
}
```

Output:

```text
GCD = 6
LCM = 144
```

## 6. Factors, perfect numbers and strong numbers

| Name | Rule | Example |
|---|---|---|
| Perfect | Sum of factors (except itself) = n | 28 = 1+2+4+7+14 |
| Strong | Sum of the factorials of digits = n | 145 = 1! + 4! + 5! |
| Happy | Keep summing the squares of digits until 1 | 19 → 82 → 68 → 100 → 1 |

```java
public class PerfectNumber {
    public static void main(String[] args) {
        int n = 28, sum = 0;
        for (int i = 1; i <= n / 2; i++) {     // no factor is larger than n/2, except n
            if (n % i == 0) sum += i;
        }
        System.out.println(sum == n);
    }
}
```

Output:

```text
true
```

## 7. Binary to decimal

```java
public class BinaryToDecimal {
    public static void main(String[] args) {
        int bin = 1101, dec = 0, place = 1;
        while (bin > 0) {
            dec += (bin % 10) * place;
            place *= 2;
            bin /= 10;
        }
        System.out.println(dec);
    }
}
```

Output:

```text
13
```

## Try yourself
1. Count the digits in a number. *(Remember: 0 has one digit.)*
2. Check whether 145 is a strong number.
3. Find the largest digit in 58291. *(Answer: 9)*
4. Print the prime factors of 84. *(Answer: 2 2 3 7. Keep dividing by i while it divides.)*
