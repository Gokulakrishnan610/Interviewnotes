# 18 – Collections (needed for DSA)

Arrays have a fixed size. **Collections** grow on their own and come with ready-made methods.

```mermaid
flowchart TD
    C[Collection] --> L[List<br/>ordered, duplicates allowed]
    C --> S[Set<br/>no duplicates]
    C --> Q[Queue<br/>first in, first out]
    L --> AL[ArrayList]
    L --> LL[LinkedList]
    S --> HS[HashSet]
    S --> LHS[LinkedHashSet]
    S --> TS[TreeSet]
    Q --> PQ[PriorityQueue]
    Q --> AD[ArrayDeque]
    M[Map<br/>key → value] --> HM[HashMap]
    M --> LHM[LinkedHashMap]
    M --> TM[TreeMap]
```

`Map` is part of the framework, but it does **not** extend `Collection`.

## 1. ArrayList

```java
import java.util.ArrayList;
import java.util.Collections;

public class ListDemo {
    public static void main(String[] args) {
        ArrayList<Integer> list = new ArrayList<>();
        list.add(30);
        list.add(10);
        list.add(20);
        list.add(1, 99);                  // insert at index 1
        System.out.println(list + " size " + list.size());
        list.remove(0);                   // removes index 0
        list.remove(Integer.valueOf(99)); // removes the VALUE 99
        list.set(0, 15);
        Collections.sort(list);
        System.out.println(list + " " + list.get(0) + " " + list.contains(20));
    }
}
```

Output:

```text
[30, 99, 10, 20] size 4
[15, 20] 15 true
```

## 2. HashMap and HashSet

```java
import java.util.HashMap;
import java.util.HashSet;
import java.util.Map;

public class MapSetDemo {
    public static void main(String[] args) {
        HashMap<String, Integer> marks = new HashMap<>();
        marks.put("Arun", 80);
        marks.put("Priya", 95);
        marks.put("Arun", 85);                         // same key: the value is replaced
        System.out.println(marks.get("Arun") + " " + marks.get("Ravi"));
        System.out.println(marks.getOrDefault("Ravi", 0) + " " + marks.containsKey("Priya"));
        for (Map.Entry<String, Integer> e : marks.entrySet()) {
            System.out.println(e.getKey() + " = " + e.getValue());
        }

        HashSet<Integer> set = new HashSet<>();
        System.out.println(set.add(5) + " " + set.add(5));   // the second add is refused
    }
}
```

Output:

```text
85 null
0 true
Priya = 95
Arun = 85
true false
```

**The counting line you will use all the time:**

```java
map.put(x, map.getOrDefault(x, 0) + 1);
```

## 3. Stack, Queue and PriorityQueue

```java
import java.util.ArrayDeque;
import java.util.PriorityQueue;

public class StackQueueDemo {
    public static void main(String[] args) {
        ArrayDeque<Integer> stack = new ArrayDeque<>();     // last in, first out
        stack.push(1);
        stack.push(2);
        stack.push(3);
        System.out.println(stack.pop() + " " + stack.peek());

        ArrayDeque<Integer> queue = new ArrayDeque<>();     // first in, first out
        queue.offer(1);
        queue.offer(2);
        queue.offer(3);
        System.out.println(queue.poll() + " " + queue.peek());

        PriorityQueue<Integer> pq = new PriorityQueue<>();  // the smallest comes out first
        pq.offer(30);
        pq.offer(10);
        pq.offer(20);
        System.out.println(pq.poll() + " " + pq.poll());
    }
}
```

Output:

```text
3 2
1 2
10 20
```

For largest-first: `new PriorityQueue<>(Collections.reverseOrder())`.

## 4. Which one should I use?

| Need | Use | Main cost |
|---|---|---|
| Access by index | `ArrayList` | get O(1), insert in the middle O(n) |
| "Have I seen this?" | `HashSet` | O(1) average |
| Count, or key → value | `HashMap` | O(1) average |
| Keep insertion order | `LinkedHashMap`, `LinkedHashSet` | O(1) average |
| Keep sorted | `TreeMap`, `TreeSet` | O(log n) |
| Undo, matching brackets | `ArrayDeque` as a stack | O(1) |
| First come, first served | `ArrayDeque` as a queue | O(1) |
| Always need the min or max | `PriorityQueue` | O(log n) |

## 5. How HashMap works inside (asked very often)

```
put("Arun", 80)
  1. hash = hashCode of "Arun"
  2. bucket index = computed from the hash and the table size
  3. bucket empty → store it
     bucket used  → compare keys with equals()
                      same key      → replace the value
                      different key → collision: add to that bucket's list
```

- Default size is 16 buckets, load factor 0.75. It doubles when more than 75% full.
- Since Java 8, a long bucket (8 or more entries, in a table of at least 64) becomes a **tree**, so the worst case is O(log n) instead of O(n).
- A `HashMap` allows one `null` key.

## 6. Sorting with your own rule

```java
import java.util.ArrayList;
import java.util.Arrays;

public class ComparatorDemo {
    public static void main(String[] args) {
        ArrayList<String> names = new ArrayList<>(Arrays.asList("Karthik", "Arun", "Priya", "Ravi"));
        // negative: a comes first, positive: b comes first
        names.sort((a, b) -> {
            if (a.length() != b.length()) return a.length() - b.length();
            return a.compareTo(b);
        });
        System.out.println(names);
    }
}
```

Output:

```text
[Arun, Ravi, Priya, Karthik]
```

`(a, b) -> ...` is a **lambda**: a short method without a name.

| Comparable | Comparator |
|---|---|
| `compareTo(other)` inside the class | `compare(a, b)` outside the class |
| One natural order | As many orders as you like |

## Solved problem: sort numbers by frequency
Highest count first. If counts are equal, the smaller number comes first.

```java
import java.util.ArrayList;
import java.util.HashMap;

public class SortByFrequency {
    public static void main(String[] args) {
        int[] a = {2, 5, 2, 8, 5, 6, 8, 8};
        HashMap<Integer, Integer> map = new HashMap<>();
        for (int x : a) map.put(x, map.getOrDefault(x, 0) + 1);

        ArrayList<Integer> keys = new ArrayList<>(map.keySet());
        keys.sort((x, y) -> {
            int cx = map.get(x), cy = map.get(y);
            if (cx != cy) return cy - cx;
            return x - y;
        });
        for (int k : keys) {
            for (int i = 0; i < map.get(k); i++) System.out.print(k + " ");
        }
        System.out.println();
    }
}
```

Output:

```text
8 8 8 2 2 5 5 6
```

## Interview questions
1. **ArrayList vs LinkedList?** ArrayList has O(1) `get`. LinkedList has O(n) `get`, but O(1) insert at the ends. ArrayList is the usual choice.
2. **HashMap vs Hashtable?** HashMap isn't synchronized and allows null. Hashtable is synchronized, old, and doesn't allow null.
3. **HashMap vs ConcurrentHashMap?** ConcurrentHashMap is safe when many threads use it.
4. **Why must you override `hashCode` with `equals`?** Equal objects must land in the same bucket. See the OOP file on Object methods.
5. **What is `ConcurrentModificationException`?** You changed a collection while a for-each loop was going through it. Use `Iterator.remove()` or `removeIf()`.

## Try yourself
1. Remove duplicates from an array but keep the order. *(LinkedHashSet)*
2. Find the first repeating number in `{1, 5, 3, 4, 3, 5}`. *(The first value whose second copy appears. Answer: 3)*

**Full reference:** Every method of every collection, one page per class: [Collections methods reference](../5_java_methods_reference/06_collections_overview.md).
