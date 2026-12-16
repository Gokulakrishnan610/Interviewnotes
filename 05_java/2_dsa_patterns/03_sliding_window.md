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
