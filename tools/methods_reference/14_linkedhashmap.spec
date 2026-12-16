@file 14_linkedhashmap.md
# 14 – LinkedHashMap: Every Method

`LinkedHashMap<K, V>` is a `HashMap` plus a **doubly linked list through all entries**, so it remembers order.

- Default: **insertion order**. Re-putting an existing key does not move it.
- With `accessOrder = true`: every `get`/`put` moves the entry to the end, so the first entry is the **least recently used**. Add `removeEldestEntry` and you have an **LRU cache** in 5 lines.
- Same O(1) operations as HashMap. All [HashMap / Map methods](13_hashmap.md) work the same way.
- Java 21 made it a `SequencedMap`: `firstEntry`, `lastEntry`, `pollFirstEntry`, `pollLastEntry`, `putFirst`, `putLast`, `reversed`, `sequencedKeySet`, `sequencedValues`, `sequencedEntrySet`.

## 1. Creating

@table
@setup Map<String, Integer> src = new TreeMap<>(Map.of("b", 2, "a", 1));
new LinkedHashMap<>() ;; Insertion order ;; new LinkedHashMap<String, Integer>()
new LinkedHashMap<>(Map m) ;; Copy, keeping m's iteration order ;; new LinkedHashMap<>(src)
new LinkedHashMap<>(int capacity) / (capacity, loadFactor) ;; Sizing ;; new LinkedHashMap<String, Integer>(32, 0.75f).size()
new LinkedHashMap<>(capacity, loadFactor, boolean accessOrder) ;; true = access order (LRU) ;; LinkedHashMap<String, Integer> lru = new LinkedHashMap<>(16, 0.75f, true); lru.put("a", 1); lru.put("b", 2); lru.put("c", 3); lru.get("a"); ;; lru
static LinkedHashMap.newLinkedHashMap(int n) ;; Sized for n mappings (Java 19) ;; LinkedHashMap.<String, Integer>newLinkedHashMap(10).isEmpty()
@end

## 2. Order in action

@table
@setup LinkedHashMap<String, Integer> m = new LinkedHashMap<>(); m.put("one", 1); m.put("two", 2); m.put("three", 3);
put(new key) ;; Goes to the end ;; m.put("four", 4); ;; m
put(existing key) ;; Value changes, position stays (insertion-order mode) ;; m.put("one", 100); ;; m
remove then put ;; To move a key to the end in insertion-order mode ;; m.remove("one"); m.put("one", 1); ;; m
keySet / values / entrySet ;; All follow the order ;; m.keySet() + " " + m.values()
@end

## 3. Everything else is the same as HashMap

@table
@setup LinkedHashMap<String, Integer> m = new LinkedHashMap<>(); m.put("one", 1); m.put("two", 2); m.put("three", 3);
get / getOrDefault / containsKey / containsValue / remove / size / isEmpty ;; Lookups as in HashMap ;; m.getOrDefault("four", 0) + " " + m.containsValue(2)
putAll / putIfAbsent / replace / replaceAll ;; Writes as in HashMap; new keys go to the end ;; m.putIfAbsent("four", 4); m.replaceAll((k, v) -> v * 10); ;; m
merge / compute / computeIfAbsent / computeIfPresent ;; As in HashMap; order kept ;; m.merge("one", 5, Integer::sum); m.computeIfAbsent("zero", k -> 0); ;; m
forEach / clear / clone / equals / hashCode / toString ;; Usual; equals ignores order ;; m.equals(Map.of("three", 3, "two", 2, "one", 1))
static newHashMap (inherited) ;; Gives a plain HashMap, not a LinkedHashMap: use newLinkedHashMap ;; LinkedHashMap.newHashMap(4).getClass().getSimpleName()
@end

## 4. SequencedMap methods (Java 21)

@table
@setup LinkedHashMap<String, Integer> m = new LinkedHashMap<>(); m.put("one", 1); m.put("two", 2); m.put("three", 3);
Map.Entry firstEntry() ;; Oldest entry (null if empty) ;; m.firstEntry()
Map.Entry lastEntry() ;; Newest entry ;; m.lastEntry()
Map.Entry pollFirstEntry() ;; Remove and return the oldest ;; m.pollFirstEntry() + " left " + m
Map.Entry pollLastEntry() ;; Remove and return the newest ;; m.pollLastEntry() + " left " + m
V putFirst(K k, V v) ;; Insert (or move) at the front ;; m.putFirst("zero", 0); ;; m
V putLast(K k, V v) ;; Insert (or move) at the end ;; m.putLast("one", 1); ;; m
SequencedMap reversed() ;; Reverse-order view ;; m.reversed()
SequencedSet sequencedKeySet() ;; Keys, with getFirst/reversed etc. ;; m.sequencedKeySet().reversed()
SequencedCollection sequencedValues() ;; Values in order ;; m.sequencedValues().getLast()
SequencedSet sequencedEntrySet() ;; Entries in order ;; m.sequencedEntrySet().getFirst()
@end

## 5. removeEldestEntry: the LRU cache

`protected boolean removeEldestEntry(Map.Entry eldest)` is called after every `put`. Return `true` to drop the oldest entry.

```java
import java.util.*;

public class LRUCacheDemo {
    static class LRUCache<K, V> extends LinkedHashMap<K, V> {
        private final int capacity;

        LRUCache(int capacity) {
            super(16, 0.75f, true);          // accessOrder = true
            this.capacity = capacity;
        }

        @Override
        protected boolean removeEldestEntry(Map.Entry<K, V> eldest) {
            return size() > capacity;
        }
    }

    public static void main(String[] args) {
        LRUCache<Integer, String> cache = new LRUCache<>(3);
        cache.put(1, "one");
        cache.put(2, "two");
        cache.put(3, "three");
        System.out.println(cache);
        cache.get(1);                        // 1 becomes most recently used
        System.out.println("after get(1): " + cache);
        cache.put(4, "four");                // over capacity: evicts least recently used (2)
        System.out.println("after put(4): " + cache);
        System.out.println("contains 2? " + cache.containsKey(2));
    }
}
```

Output:

```text
{1=one, 2=two, 3=three}
after get(1): {2=two, 3=three, 1=one}
after put(4): {3=three, 1=one, 4=four}
contains 2? false
```

## 6. Interview points
- HashMap: no order. LinkedHashMap: insertion (or access) order. TreeMap: sorted by key.
- LRU cache = `LinkedHashMap(capacity, 0.75f, true)` + `removeEldestEntry`. Interviewers may then ask you to build it yourself with a HashMap + doubly linked list (same idea).
- In access-order mode even `get` changes the structure, so iterating while calling `get` throws `ConcurrentModificationException`.
- `LinkedHashSet` is built on `LinkedHashMap`, exactly like `HashSet` on `HashMap`.
