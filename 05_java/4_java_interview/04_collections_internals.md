# 04 – Collections Internals

How to **use** collections is in [Core Java 18](../1_core_java/18_collections.md). This file is how they work **inside**, which is what interviews test.

## 1. The collection hierarchy

```mermaid
flowchart TB
    I[Iterable] --> C[Collection]
    C --> L[List]
    C --> S[Set]
    C --> Q[Queue]
    L --> AL[ArrayList]
    L --> LL[LinkedList]
    L --> V["Vector (old, synchronized)"]
    S --> HS[HashSet]
    HS --> LHS[LinkedHashSet]
    S --> TS["TreeSet (sorted)"]
    Q --> PQ["PriorityQueue (heap)"]
    Q --> DQ[Deque]
    DQ --> AD[ArrayDeque]
    M["Map (not a Collection)"] --> HM[HashMap]
    HM --> LHM[LinkedHashMap]
    M --> TM["TreeMap (sorted)"]
    M --> CHM[ConcurrentHashMap]
    M --> HT["Hashtable (old)"]
```

## 2. How HashMap works (the most asked Java question)

```mermaid
flowchart LR
    K["put(apple, 10)"] --> H["hashCode() then spread:<br/>h ^ (h >>> 16)"]
    H --> IDX["index = hash & (n - 1)"]
    IDX --> B3
    subgraph Table["Array of buckets (n = 16)"]
        B0[0]
        B3["3: apple=10 → mango=7"]
        B9["9: red-black tree<br/>(when > 8 nodes)"]
    end
```

**`put(key, value)`:**
1. Call `key.hashCode()` and mix the high bits into the low bits (`h ^ (h >>> 16)`) so keys spread better.
2. Find the bucket: `index = hash & (n - 1)` (same as `hash % n` because `n` is a power of 2).
3. Bucket empty → store a new node there.
4. Bucket not empty (a **collision**) → walk the nodes: if one has the same hash **and** `equals()` the key, **replace** its value; otherwise add a new node at the end.
5. If a bucket's list grows past **8** nodes (and the table has at least 64 buckets), it turns into a **red-black tree**: lookups in that bucket go from O(n) to O(log n). It turns back into a list at 6.
6. If `size > capacity × load factor` (16 × 0.75 = 12), the table **doubles** and every entry is moved (rehashing).

**`get(key)`:** same hash → same bucket → find the node whose key `equals()` the given key.

| Fact | Value |
|---|---|
| Default capacity | 16 |
| Load factor | 0.75 |
| Treeify threshold | 8 (untreeify at 6, needs capacity ≥ 64) |
| Null key | One allowed, stored in bucket 0 |
| Order | None guaranteed |
| Average get/put | O(1); worst O(log n) since Java 8 (was O(n)) |

```java
import java.util.HashMap;
import java.util.Map;

class BadKey {
    String name;
    BadKey(String name) { this.name = name; }
    @Override public int hashCode() { return 1; }            // every key collides!
    @Override public boolean equals(Object o) {
        return o instanceof BadKey k && k.name.equals(name);
    }
}

public class HashMapDemo {
    public static void main(String[] args) {
        Map<String, Integer> stock = new HashMap<>();
        stock.put("apple", 10);
        stock.put("apple", 15);           // same key: value replaced, size stays 1
        stock.put(null, 0);               // one null key allowed
        System.out.println(stock.get("apple") + " " + stock.size());

        Map<BadKey, Integer> slow = new HashMap<>();
        for (int i = 0; i < 1000; i++) slow.put(new BadKey("k" + i), i);
        System.out.println(slow.get(new BadKey("k500")));   // still correct, just slower
    }
}
```

Output:

```text
15 2
500
```

A bad `hashCode()` never makes HashMap **wrong**, only **slow** (all keys in one bucket).

### Trap: a mutable key

```java
import java.util.HashMap;
import java.util.List;
import java.util.ArrayList;
import java.util.Map;

public class MutableKey {
    public static void main(String[] args) {
        List<Integer> key = new ArrayList<>(List.of(1, 2));
        Map<List<Integer>, String> map = new HashMap<>();
        map.put(key, "found");
        key.add(3);                                   // hashCode changes!
        System.out.println(map.get(key));             // looks in the wrong bucket
        System.out.println(map.containsValue("found"));
    }
}
```

Output:

```text
null
true
```

The entry is still in the map, but nobody can find it. That's why keys should be **immutable** (`String`, `Integer`, records).

## 3. HashMap vs Hashtable vs ConcurrentHashMap vs synchronizedMap

| | HashMap | Hashtable | `Collections.synchronizedMap` | ConcurrentHashMap |
|---|---|---|---|---|
| Thread-safe | No | Yes | Yes | Yes |
| How | — | Every method `synchronized` (one lock) | One lock around the map | Lock-free reads; CAS + lock **per bucket** for writes (Java 8) |
| Speed with many threads | — | Slow | Slow | **Fast** |
| Null key/value | 1 null key, null values | None | Same as wrapped map | **None** (null would be ambiguous: "absent" or "null"?) |
| Iterator | Fail-fast | Fail-fast (Enumerator isn't) | Fail-fast | Weakly consistent (never throws CME) |

Before Java 8, ConcurrentHashMap used 16 **segments** (16 separate locks). Java 8 replaced them with per-bucket locking and CAS.

## 4. ArrayList vs LinkedList

| | ArrayList | LinkedList |
|---|---|---|
| Inside | Resizable array | Doubly linked list |
| `get(i)` | O(1) | O(n) |
| Add at end | O(1) amortised | O(1) |
| Insert/remove in middle | O(n) (shift elements) | O(1) **after** you reach the spot (reaching it is O(n)) |
| Memory | Small | Extra 2 pointers per element |
| Use | Almost always | Rarely; as a queue prefer `ArrayDeque` |

**ArrayList growth:** default capacity 10; when full, new capacity = old × 1.5 and the elements are copied.

## 5. Fail-fast vs fail-safe

```java
import java.util.ArrayList;
import java.util.Iterator;
import java.util.List;
import java.util.concurrent.CopyOnWriteArrayList;

public class FailFastDemo {
    public static void main(String[] args) {
        List<Integer> nums = new ArrayList<>(List.of(1, 2, 3, 4));
        try {
            for (Integer n : nums) {
                if (n == 2) nums.remove(n);      // changing the list while looping
            }
        } catch (java.util.ConcurrentModificationException e) {
            System.out.println("ConcurrentModificationException");
        }

        Iterator<Integer> it = nums.iterator();  // the right way: iterator.remove()
        while (it.hasNext()) if (it.next() % 2 == 0) it.remove();
        System.out.println(nums);

        List<Integer> safe = new CopyOnWriteArrayList<>(List.of(1, 2, 3));
        for (Integer n : safe) safe.add(n * 10); // loops over a snapshot: no exception
        System.out.println(safe);
    }
}
```

Output:

```text
ConcurrentModificationException
[1, 3]
[1, 2, 3, 10, 20, 30]
```

Fail-fast iterators keep a `modCount`; if it changes behind their back, they throw. `removeIf(n -> n % 2 == 0)` is the shortest correct way.

## 6. LRU cache with LinkedHashMap (asked as a coding question)

```java
import java.util.LinkedHashMap;
import java.util.Map;

class LruCache<K, V> extends LinkedHashMap<K, V> {
    private final int capacity;
    LruCache(int capacity) {
        super(16, 0.75f, true);                  // true = order by ACCESS, not insertion
        this.capacity = capacity;
    }
    @Override
    protected boolean removeEldestEntry(Map.Entry<K, V> eldest) {
        return size() > capacity;                // drop the least recently used
    }
}

public class LruDemo {
    public static void main(String[] args) {
        LruCache<String, Integer> cache = new LruCache<>(2);
        cache.put("a", 1);
        cache.put("b", 2);
        cache.get("a");                          // "a" is now most recently used
        cache.put("c", 3);                       // evicts "b"
        System.out.println(cache.keySet());
    }
}
```

Output:

```text
[a, c]
```

If they say "without LinkedHashMap", use a `HashMap<K, Node>` + your own doubly linked list: O(1) get and put.

## 7. Quick questions
1. **How does HashSet work?** It's a `HashMap` inside; your element is the key, and the value is a dummy `PRESENT` object.
2. **TreeMap inside?** A red-black tree; keys sorted by `Comparable` or a `Comparator`; O(log n). No null key.
3. **Comparable vs Comparator?** `Comparable.compareTo()` is inside the class (one natural order). `Comparator.compare()` is outside (many orders, e.g. `Comparator.comparing(Student::getMarks).reversed()`).
4. **Why is HashMap capacity a power of 2?** So `hash & (n-1)` can replace the slower `%`, and resizing moves each entry to either the same index or `index + oldCapacity`.
5. **What happens if two keys have the same hashCode?** They go to the same bucket; `equals()` tells them apart.
6. **Can we sort a HashMap by value?** Not in place. `map.entrySet().stream().sorted(Map.Entry.comparingByValue())...`, or put entries in a list and sort.
7. **`Iterator` vs `ListIterator`?** `ListIterator` works only on lists, moves both ways, and can `add`/`set`.
8. **`Arrays.asList()` trap?** Fixed size: `add()` throws `UnsupportedOperationException`. `List.of()` is fully immutable and rejects nulls.
9. **`PriorityQueue` order?** A binary **min-heap**: `poll()` gives the smallest; iterating it is **not** sorted.
10. **Which collection for a stack?** `ArrayDeque` (`push`/`pop`), not the old synchronized `Stack` class.
