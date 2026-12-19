# 03 – Sliding Window

**Use it for:** the longest, shortest or best **continuous** part of an array or string.

**Idea:** don't recalculate the whole part each time. When it moves by one, add the new element and remove the old one.

```
[2 1 5] 1 3 2     sum = 8
 2 [1 5 1] 3 2    sum = 8 - 2 + 1 = 7
 2 1 [5 1 3] 2    sum = 7 - 1 + 3 = 9    ← best
 2 1 5 [1 3 2]    sum = 9 - 5 + 2 = 6
```

| Type | Window size | Example |
|---|---|---|
| Fixed | Given as k | Max sum of k elements |
| Variable | Grows and shrinks | Longest substring without repeats |

## Problem 1 (fixed): maximum sum of k continuous elements
Brute force adds k numbers for every start: O(n × k). The window needs only O(n).

<!-- how-it-works -->
**How it works, step by step**

`a = {2, 1, 5, 1, 3, 2}`, k = 3:

Shaded = the window of 3.

```steps
2 1 5 1 3 2 :: start=0 end=2 :: First window: 2 + 1 + 5 = 8. best = 8 :: win=0..2
2 1 5 1 3 2 :: start=1 end=3 :: Slide: add 1, remove 2 → sum 7. best = 8 :: win=1..3
2 1 5 1 3 2 :: start=2 end=4 :: Slide: add 3, remove 1 → sum 9. best = 9 :: win=2..4 g=4
2 1 5 1 3 2 :: start=3 end=5 :: Slide: add 2, remove 5 → sum 6. best = 9 :: win=3..5
```


```java
public class MaxSumK {
    public static void main(String[] args) {
        int[] a = {2, 1, 5, 1, 3, 2};
        int k = 3, sum = 0;
        for (int i = 0; i < k; i++) sum += a[i];      // first window
        int best = sum;
        for (int i = k; i < a.length; i++) {
            sum += a[i] - a[i - k];                   // add the new one, remove the old one
            best = Math.max(best, sum);
        }
        System.out.println(best);
    }
}
```

Output:

```text
9
```

## Template for a variable window

```java
int left = 0;
for (int right = 0; right < n; right++) {
    // 1. add a[right] to the window
    while (/* the window breaks the rule */) {
        // 2. remove a[left]
        left++;
    }
    // 3. the window is valid here: update the LONGEST answer
}
```

For the **shortest** answer, update inside the `while` loop, which then runs while the window *is* valid.

## Problem 2 (variable): longest substring without repeating characters

<!-- how-it-works -->
**How it works, step by step**

`s = "abcabcbb"`:

Shaded = the current window with no repeated letter.

```steps
a b c a b c b b :: left=0 right=0 :: 'a' is new. Window "a", size 1, best 1. :: win=0..0
a b c a b c b b :: left=0 right=1 :: 'b' is new. Window "ab", size 2, best 2. :: win=0..1
a b c a b c b b :: left=0 right=2 :: 'c' is new. Window "abc", size 3, best 3. :: win=0..2
a b c a b c b b :: left=1 right=3 :: 'a' was already inside: removed 'a' from the left. Window "bca", size 3, best 3. :: win=1..3
a b c a b c b b :: left=2 right=4 :: 'b' was already inside: removed 'b' from the left. Window "cab", size 3, best 3. :: win=2..4
a b c a b c b b :: left=3 right=5 :: 'c' was already inside: removed 'c' from the left. Window "abc", size 3, best 3. :: win=3..5
a b c a b c b b :: left=5 right=6 :: 'b' was already inside: removed 'a', 'b' from the left. Window "cb", size 2, best 3. :: win=5..6
a b c a b c b b :: left=7 right=7 :: 'b' was already inside: removed 'c', 'b' from the left. Window "b", size 1, best 3. :: win=7..7
```


```java
import java.util.HashSet;

public class LongestUnique {
    public static void main(String[] args) {
        String s = "abcabcbb";
        HashSet<Character> window = new HashSet<>();
        int left = 0, best = 0;
        for (int right = 0; right < s.length(); right++) {
            char c = s.charAt(right);
            while (window.contains(c)) {          // shrink until c is no longer inside
                window.remove(s.charAt(left));
                left++;
            }
            window.add(c);
            best = Math.max(best, right - left + 1);    // window size
        }
        System.out.println(best);
    }
}
```

Output:

```text
3
```

It looks like two loops, but `left` and `right` each move forward at most n times, so it is O(n).

## Problem 3: shortest subarray with sum ≥ target (positive numbers)

<!-- how-it-works -->
**How it works, step by step**

`a = {2, 3, 1, 2, 4, 3}`, target 7:

Shaded = the window. Green = the shortest window found (length 2: 4 + 3).

```steps
2 3 1 2 4 3 :: left=0 right=0 :: Add 2: sum 2 < 7, keep growing. :: win=0..0
2 3 1 2 4 3 :: left=0 right=1 :: Add 3: sum 5 < 7, keep growing. :: win=0..1
2 3 1 2 4 3 :: left=0 right=2 :: Add 1: sum 6 < 7, keep growing. :: win=0..2
2 3 1 2 4 3 :: left=0 right=3 :: sum 8 ≥ 7: length 4, best 4. Drop 2 from the left. :: win=0..3
2 3 1 2 4 3 :: left=1 right=4 :: sum 10 ≥ 7: length 4, best 4. Drop 3 from the left. :: win=1..4
2 3 1 2 4 3 :: left=2 right=4 :: sum 7 ≥ 7: length 3, best 3. Drop 1 from the left. :: win=2..4
2 3 1 2 4 3 :: left=3 right=5 :: sum 9 ≥ 7: length 3, best 3. Drop 2 from the left. :: win=3..5
2 3 1 2 4 3 :: left=4 right=5 :: sum 7 ≥ 7: length 2, best 2. Drop 4 from the left. :: win=4..5 g=4..5
```


```java
public class MinSubarray {
    public static void main(String[] args) {
        int[] a = {2, 3, 1, 2, 4, 3};
        int target = 7, left = 0, sum = 0, best = Integer.MAX_VALUE;
        for (int right = 0; right < a.length; right++) {
            sum += a[right];
            while (sum >= target) {                 // valid: try to make it shorter
                best = Math.min(best, right - left + 1);
                sum -= a[left++];
            }
        }
        System.out.println(best == Integer.MAX_VALUE ? 0 : best);
    }
}
```

Output:

```text
2
```

This works only when numbers are positive. With negatives, use a prefix sum (file 04).

## Problem 4: longest substring with at most k different characters

<!-- how-it-works -->
**How it works, step by step**

`s = "eceba"`, at most 2 different letters:

Shaded = the window with at most 2 different letters.

```steps
e c e b a :: left=0 right=0 :: Add 'e'. Counts {e=1}, size 1, best 1. :: win=0..0
e c e b a :: left=0 right=1 :: Add 'c'. Counts {e=1, c=1}, size 2, best 2. :: win=0..1
e c e b a :: left=0 right=2 :: Add 'e'. Counts {e=2, c=1}, size 3, best 3. :: win=0..2
e c e b a :: left=2 right=3 :: Add 'b': 3 kinds, so drop 'e', 'c' from the left. Counts {e=1, b=1}, size 2, best 3. :: win=2..3
e c e b a :: left=3 right=4 :: Add 'a': 3 kinds, so drop 'e' from the left. Counts {b=1, a=1}, size 2, best 3. :: win=3..4
```


```java
import java.util.HashMap;

public class AtMostK {
    public static void main(String[] args) {
        String s = "eceba";
        int k = 2, left = 0, best = 0;
        HashMap<Character, Integer> map = new HashMap<>();
        for (int right = 0; right < s.length(); right++) {
            char c = s.charAt(right);
            map.put(c, map.getOrDefault(c, 0) + 1);
            while (map.size() > k) {
                char out = s.charAt(left++);
                map.put(out, map.get(out) - 1);
                if (map.get(out) == 0) map.remove(out);
            }
            best = Math.max(best, right - left + 1);
        }
        System.out.println(best);
    }
}
```

Output:

```text
3
```

## Try yourself
1. Average of every window of size k.
2. Longest run of 1s if you may flip at most 2 zeros: `{1,1,1,0,0,0,1,1,1,1,0}`. *(Answer: 6. Rule: zeros in the window ≤ 2)*
3. Does `"eidbaooo"` contain a rearrangement of `"ab"`? *(Fixed window of 2 with letter counts. Answer: yes)*

<!-- practice-link -->
**Next:** [Sliding Window: practice questions](03_sliding_window_practice.md), 13 LeetCode problems by level (Infosys/Accenture, Zoho, Google/Amazon).
