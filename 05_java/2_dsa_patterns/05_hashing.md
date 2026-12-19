# 05 – Hashing

**Idea:** remember what you have seen in a `HashMap` or `HashSet`. Searching takes O(1) on average instead of O(n).

| Need | Use |
|---|---|
| Seen before? | `HashSet` |
| How many times? | `HashMap<value, count>` |
| Where did I see it? | `HashMap<value, index>` |
| Group similar things | `HashMap<key, list>` |

## Problem 1: two sum (unsorted, return the indexes)
For each `x`, ask: "Have I already seen `target - x`?"

<!-- how-it-works -->
**How it works, step by step**

`a = {2, 7, 11, 15}`, target 26:

```steps
2 7 11 15 :: i=0 :: Need 26 − 2 = 24. Seen {}: not there. Store 2→0. :: dim=1..3
2 7 11 15 :: i=1 :: Need 26 − 7 = 19. Seen {2→0}: not there. Store 7→1. :: dim=2..3
2 7 11 15 :: i=2 :: Need 26 − 11 = 15. Seen {2→0, 7→1}: not there. Store 11→2. :: dim=3..3
2 7 11 15 :: i=3 :: Need 26 − 15 = 11. Seen {2→0, 7→1, 11→2} has 11 at index 2 → print **2 3** :: g=2,3
```


```java
import java.util.HashMap;

public class TwoSum {
    public static void main(String[] args) {
        int[] a = {2, 7, 11, 15};
        int target = 26;
        HashMap<Integer, Integer> seen = new HashMap<>();   // value → index
        for (int i = 0; i < a.length; i++) {
            int need = target - a[i];
            if (seen.containsKey(need)) {
                System.out.println(seen.get(need) + " " + i);
                break;
            }
            seen.put(a[i], i);           // store after checking, so it never pairs with itself
        }
    }
}
```

Output:

```text
2 3
```

## Problem 2: group anagrams
Anagrams become the same word when sorted, so use the sorted word as the key.

<!-- how-it-works -->
**How it works, step by step**

```mermaid
flowchart LR
    eat --> K1["sorted key: aet"]
    tea --> K1
    ate --> K1
    tan --> K2["sorted key: ant"]
    nat --> K2
    bat --> K3["sorted key: abt"]
    K1 --> G1["eat, tea, ate"]:::ok
    K2 --> G2["tan, nat"]:::ok
    K3 --> G3["bat"]:::ok
classDef ok fill:#2e7d32,color:#fff,stroke:#1b5e20
```

Every word is sorted to make its key; words with the same key land in the same list.


```java
import java.util.ArrayList;
import java.util.Arrays;
import java.util.LinkedHashMap;

public class GroupAnagrams {
    public static void main(String[] args) {
        String[] words = {"eat", "tea", "tan", "ate", "nat", "bat"};
        LinkedHashMap<String, ArrayList<String>> map = new LinkedHashMap<>();
        for (String w : words) {
            char[] c = w.toCharArray();
            Arrays.sort(c);
            String key = new String(c);
            if (!map.containsKey(key)) map.put(key, new ArrayList<>());
            map.get(key).add(w);
        }
        System.out.println(map.values());
    }
}
```

Output:

```text
[[eat, tea, ate], [tan, nat], [bat]]
```

## Problem 3: longest run of consecutive numbers (any order)
Sorting takes O(n log n). With a set it is O(n): start counting only from a number that has **no** `x - 1`.

<!-- how-it-works -->
**How it works, step by step**

```mermaid
flowchart LR
    n1((1)):::ok --> n2((2)) --> n3((3)) --> n4((4))
    n100((100)):::ok
    n200((200)):::ok
classDef ok fill:#2e7d32,color:#fff,stroke:#1b5e20
```

Green numbers have no `x − 1` in the set, so a run starts there. Only those start counting, so every number is visited a small number of times.

| x | Is x − 1 in the set? | Run counted | Length | Best |
|---|---|---|---|---|
| 1 | 0 missing → start | 1 → 2 → 3 → 4 | 4 | 4 |
| 2 | 1 present → skip |  |  | 4 |
| 3 | 2 present → skip |  |  | 4 |
| 4 | 3 present → skip |  |  | 4 |
| 100 | 99 missing → start | 100 | 1 | 4 |
| 200 | 199 missing → start | 200 | 1 | 4 |

The table shows the numbers in sorted order to make it easy to read; the set visits them in any order and the answer is the same.


```java
import java.util.HashSet;

public class LongestConsecutive {
    public static void main(String[] args) {
        int[] a = {100, 4, 200, 1, 3, 2};
        HashSet<Integer> set = new HashSet<>();
        for (int x : a) set.add(x);
        int best = 0;
        for (int x : set) {
            if (!set.contains(x - 1)) {          // x is the start of a run
                int length = 1;
                while (set.contains(x + length)) length++;
                best = Math.max(best, length);
            }
        }
        System.out.println(best);
    }
}
```

Output:

```text
4
```

## Problem 4: majority element (appears more than n/2 times) without extra space
**Boyer–Moore voting:** the same value votes +1 and a different value votes -1. The majority always survives.

<!-- how-it-works -->
**How it works, step by step**

`a = {2, 2, 1, 1, 1, 2, 2}`:

```steps
2 2 1 1 1 2 2 :: i=0 :: votes 0, so 2 becomes the candidate. 2 is the candidate: votes +1 → candidate 2, votes 1 :: dim=1..6
2 2 1 1 1 2 2 :: i=1 :: 2 is the candidate: votes +1 → candidate 2, votes 2 :: dim=2..6
2 2 1 1 1 2 2 :: i=2 :: 1 is not the candidate: votes −1 → candidate 2, votes 1 :: dim=3..6
2 2 1 1 1 2 2 :: i=3 :: 1 is not the candidate: votes −1 → candidate 2, votes 0 :: dim=4..6
2 2 1 1 1 2 2 :: i=4 :: votes 0, so 1 becomes the candidate. 1 is the candidate: votes +1 → candidate 1, votes 1 :: dim=5..6
2 2 1 1 1 2 2 :: i=5 :: 2 is not the candidate: votes −1 → candidate 1, votes 0 :: dim=6..6
2 2 1 1 1 2 2 :: i=6 :: votes 0, so 2 becomes the candidate. 2 is the candidate: votes +1 → candidate 2, votes 1
```


```java
public class Majority {
    public static void main(String[] args) {
        int[] a = {2, 2, 1, 1, 1, 2, 2};
        int candidate = 0, votes = 0;
        for (int x : a) {
            if (votes == 0) candidate = x;
            votes += (x == candidate) ? 1 : -1;
        }
        System.out.println(candidate);
    }
}
```

Output:

```text
2
```

If a majority isn't guaranteed, count the candidate once more to confirm.

## Try yourself
1. Find the common elements of two unsorted arrays.
2. Are `"egg"` and `"add"` the same shape (isomorphic)? *(Map letters both ways. Answer: yes)*
3. Find the first non-repeating number in an array.

<!-- practice-link -->
**Next:** [Hashing: practice questions](05_hashing_practice.md), 15 LeetCode problems by level (Infosys/Accenture, Zoho, Google/Amazon).
