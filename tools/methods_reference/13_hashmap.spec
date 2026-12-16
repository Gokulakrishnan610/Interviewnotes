@file 13_hashmap.md
# 13 – HashMap: Every Method (and every Map method)

`HashMap<K, V>` stores **key → value** pairs. Keys are unique; looking up by key is **O(1)** on average. It is the most used collection in interviews (frequency counts, two-sum, grouping, caching).

## 1. How it works inside

- An array of **buckets** (`Node<K,V>[] table`), default size **16**, **load factor 0.75**.
- `put(k, v)`: compute `hash = h ^ (h >>> 16)` where `h = k.hashCode()`, then bucket index = `hash & (n - 1)`.
- Same bucket (a **collision**): entries are chained in a linked list. When one bucket has more than **8** entries (and the table has at least 64 buckets), the list turns into a **red-black tree** (O(log n) worst case instead of O(n)). It turns back into a list at 6.
- When `size > capacity × 0.75` the table **doubles** and entries are spread again (rehash).
- Keys are matched with `hashCode()` first, then `equals()`. One `null` key is allowed (it goes to bucket 0); null values are allowed too.
- No order guarantee. Not synchronized.

```mermaid
flowchart LR
    subgraph table[table: 16 buckets]
        b0[0]
        b1[1]
        b5[5]
        b9[9]
    end
    b1 --> n1["apple=3"] --> n2["grape=7"]
    b5 --> n3["kiwi=1"]
    b9 --> n4["mango=4"]
```

## 2. Creating

@table
@setup Map<String, Integer> src = Map.of("a", 1);
new HashMap<>() ;; Empty (16 buckets, load factor 0.75) ;; new HashMap<String, Integer>()
new HashMap<>(int capacity) ;; Starting capacity (rounded up to a power of 2) ;; new HashMap<String, Integer>(100).size()
new HashMap<>(int capacity, float loadFactor) ;; Both ;; new HashMap<String, Integer>(16, 0.5f).isEmpty()
new HashMap<>(Map m) ;; Copy of another map ;; new HashMap<>(src)
static HashMap.newHashMap(int n) ;; Sized to hold n mappings without resizing (Java 19) ;; HashMap.<String, Integer>newHashMap(1000).size()
Map.of(k1, v1, ...) ;; Unmodifiable map, up to 10 pairs (no null keys or values) ;; Map.of("x", 1, "y", 2).get("y")
Map.ofEntries(Map.entry(k, v), ...) ;; Unmodifiable map, any number of pairs ;; Map.ofEntries(Map.entry("k", 9)).get("k")
Map.copyOf(Map m) ;; Unmodifiable copy (Java 10) ;; Map.copyOf(src).put("z", 0)
Map.entry(k, v) ;; Create a standalone immutable pair ;; Map.entry("key", 42)
@end

## 3. Adding and updating

@table
@setup Map<String, Integer> m = new HashMap<>(Map.of("apple", 3, "kiwi", 1));
V put(K key, V value) ;; Add or overwrite; returns the OLD value (or null) ;; m.put("mango", 4)
+ put(existing key) ;; Overwrites and returns the old value ;; m.put("apple", 10)
+ put (effect) ;; The map after overwriting ;; m.put("apple", 10); ;; m.get("apple")
+ put(null, v) ;; One null key is allowed ;; m.put(null, 0); ;; m.get(null)
void putAll(Map m) ;; Copy all pairs in (overwrites duplicates) ;; m.putAll(Map.of("kiwi", 5, "fig", 2)); ;; new TreeMap<>(m)
V putIfAbsent(K key, V value) ;; Put only if the key is missing (or maps to null); returns current value ;; m.putIfAbsent("apple", 99); ;; m.get("apple")
+ putIfAbsent(new key) ;; Missing → added, returns null ;; m.putIfAbsent("pear", 7)
V replace(K key, V value) ;; Change only if the key exists ;; m.replace("grape", 5); ;; m.containsKey("grape")
boolean replace(K key, V oldValue, V newValue) ;; Change only if currently oldValue ;; m.replace("kiwi", 1, 50); ;; m.get("kiwi")
void replaceAll(BiFunction f) ;; Change every value ;; m.replaceAll((k, v) -> v * 100); ;; new TreeMap<>(m)
V merge(K key, V value, BiFunction f) ;; Missing → put value; present → f(old, value). Perfect for counting ;; m.merge("apple", 1, Integer::sum); m.merge("plum", 1, Integer::sum); ;; new TreeMap<>(m)
+ merge returning null ;; If f returns null the key is removed ;; m.merge("kiwi", 1, (a, b) -> null); ;; m.containsKey("kiwi")
V compute(K key, BiFunction f) ;; New value = f(key, oldValue or null) ;; m.compute("apple", (k, v) -> v == null ? 1 : v + 1); ;; m.get("apple")
+ compute on missing key ;; v is null ;; m.compute("lime", (k, v) -> v == null ? 1 : v + 1); ;; m.get("lime")
V computeIfAbsent(K key, Function f) ;; Only if missing: put f(key). Perfect for Map<K, List<V>> ;; Map<String, List<Integer>> g = new HashMap<>(); g.computeIfAbsent("even", k -> new ArrayList<>()).add(2); g.computeIfAbsent("even", k -> new ArrayList<>()).add(4); ;; g
V computeIfPresent(K key, BiFunction f) ;; Only if present: replace with f(key, old) (null removes) ;; m.computeIfPresent("kiwi", (k, v) -> v + 100); ;; m.get("kiwi")
@end

## 4. Reading

@table
@setup Map<String, Integer> m = new HashMap<>(Map.of("apple", 3, "kiwi", 1));
V get(Object key) ;; Value, or null if the key is missing ;; m.get("apple")
+ get(missing) ;; null (beware unboxing into int → NullPointerException) ;; m.get("banana")
V getOrDefault(Object key, V def) ;; Value, or def if missing ;; m.getOrDefault("banana", 0)
boolean containsKey(Object key) ;; O(1) ;; m.containsKey("kiwi")
boolean containsValue(Object value) ;; O(n): scans every entry ;; m.containsValue(3)
int size() ;; Number of pairs ;; m.size()
boolean isEmpty() ;; No pairs? ;; m.isEmpty()
@end

## 5. Removing

@table
@setup Map<String, Integer> m = new HashMap<>(Map.of("apple", 3, "kiwi", 1, "fig", 8));
V remove(Object key) ;; Remove; returns the old value (or null) ;; m.remove("kiwi")
boolean remove(Object key, Object value) ;; Remove only if it maps to that value ;; m.remove("apple", 99)
void clear() ;; Remove all ;; m.clear(); ;; m
+ remove by value condition ;; Use the entrySet / values view ;; m.values().removeIf(v -> v < 5); ;; m
+ remove keys by condition ;; keySet view ;; m.keySet().removeIf(k -> k.startsWith("f")); ;; new TreeMap<>(m)
@end

## 6. Views and iterating

`keySet()`, `values()` and `entrySet()` are **live views**: removing from them removes from the map.

@table
@setup Map<String, Integer> m = new TreeMap<>(Map.of("apple", 3, "kiwi", 1, "fig", 8));
Set<K> keySet() ;; All keys ;; m.keySet()
Collection<V> values() ;; All values (may contain duplicates) ;; m.values()
Set<Map.Entry<K, V>> entrySet() ;; All pairs ;; m.entrySet()
+ for (Map.Entry e : entrySet()) ;; The best way to loop over keys AND values ;; StringBuilder sb = new StringBuilder(); for (Map.Entry<String, Integer> e : m.entrySet()) sb.append(e.getKey()).append(':').append(e.getValue()).append(' '); ;; sb
void forEach(BiConsumer action) ;; Loop with a lambda ;; StringBuilder sb = new StringBuilder(); m.forEach((k, v) -> sb.append(k.charAt(0)).append(v)); ;; sb
+ entry.setValue(v) ;; Change a value while iterating ;; for (Map.Entry<String, Integer> e : m.entrySet()) e.setValue(e.getValue() * 2); ;; m
+ key with the max value ;; Stream over entries ;; m.entrySet().stream().max(Map.Entry.comparingByValue()).get().getKey()
+ sort by value ;; Entries sorted by value, descending ;; m.entrySet().stream().sorted(Map.Entry.<String, Integer>comparingByValue().reversed()).map(Map.Entry::getKey).toList()
+ HashMap iteration order ;; Inserted one, two, three, four: comes out in bucket order, not insertion order ;; Map<String, Integer> h = new HashMap<>(); h.put("one", 1); h.put("two", 2); h.put("three", 3); h.put("four", 4); ;; h.keySet()
@end

## 7. Map.Entry methods

@table
@setup Map.Entry<String, Integer> e = new AbstractMap.SimpleEntry<>("age", 21);
K getKey() ;; The key ;; e.getKey()
V getValue() ;; The value ;; e.getValue()
V setValue(V v) ;; Change the value (not allowed on Map.entry / Map.of entries); returns old ;; e.setValue(22)
+ Map.entry(..).setValue ;; Immutable entry ;; Map.entry("a", 1).setValue(2)
static comparingByKey() / comparingByValue() ;; Comparators for sorting entries (also take a Comparator) ;; Stream.of(Map.entry("b", 1), Map.entry("a", 2)).sorted(Map.Entry.comparingByKey()).toList()
static Map.Entry.copyOf(Entry e) ;; Immutable copy of an entry (Java 17) ;; Map.Entry.copyOf(e)
equals / hashCode ;; Same key and same value ;; e.equals(Map.entry("age", 21))
@end

## 8. Other methods

@table
@setup HashMap<String, Integer> m = new HashMap<>(Map.of("a", 1, "b", 2));
Object clone() ;; Shallow copy ;; ((HashMap<String, Integer>) m.clone()).size()
boolean equals(Object o) ;; Same pairs, any order, any Map type ;; m.equals(new TreeMap<>(Map.of("b", 2, "a", 1)))
int hashCode() ;; Sum of entry hash codes ;; m.hashCode() == Map.of("a", 1, "b", 2).hashCode()
String toString() ;; {k=v, k=v} ;; new TreeMap<>(m).toString()
@end

## 9. Practice program: the five most common HashMap patterns

```java
import java.util.*;

public class HashMapPatterns {
    public static void main(String[] args) {
        // 1. frequency count
        Map<Character, Integer> freq = new TreeMap<>();
        for (char c : "mississippi".toCharArray()) freq.merge(c, 1, Integer::sum);
        System.out.println("freq " + freq);

        // 2. two sum: value -> index
        int[] nums = {2, 7, 11, 15};
        int target = 18;
        Map<Integer, Integer> seen = new HashMap<>();
        for (int i = 0; i < nums.length; i++) {
            Integer j = seen.get(target - nums[i]);
            if (j != null) System.out.println("two sum -> [" + j + ", " + i + "]");
            seen.put(nums[i], i);
        }

        // 3. group anagrams
        Map<String, List<String>> groups = new TreeMap<>();
        for (String w : List.of("eat", "tea", "tan", "ate", "nat", "bat")) {
            char[] key = w.toCharArray();
            Arrays.sort(key);
            groups.computeIfAbsent(new String(key), k -> new ArrayList<>()).add(w);
        }
        System.out.println("groups " + groups.values());   // TreeMap: keys abt, aet, ant in order

        // 4. first non-repeating character (LinkedHashMap keeps order)
        Map<Character, Integer> order = new LinkedHashMap<>();
        for (char c : "aabbcdeec".toCharArray()) order.merge(c, 1, Integer::sum);
        for (Map.Entry<Character, Integer> e : order.entrySet()) {
            if (e.getValue() == 1) { System.out.println("first unique " + e.getKey()); break; }
        }

        // 5. counting with getOrDefault and finding the max
        Map<String, Integer> votes = new HashMap<>();
        for (String v : List.of("A", "B", "A", "C", "A", "B")) votes.put(v, votes.getOrDefault(v, 0) + 1);
        String winner = Collections.max(votes.entrySet(), Map.Entry.comparingByValue()).getKey();
        System.out.println("winner " + winner + " with " + votes.get(winner));
    }
}
```

Output:

```text
freq {i=4, m=1, p=2, s=4}
two sum -> [1, 2]
groups [[bat], [eat, tea, ate], [tan, nat]]
first unique d
winner A with 3
```

## 10. Interview points
- `put` on an existing key **replaces** the value and returns the old one.
- `get` returns `null` both for "missing key" and "key mapped to null": use `containsKey` to tell them apart.
- `int x = map.get("missing");` throws `NullPointerException` (unboxing null).
- Mutable keys are dangerous: if a key's `hashCode` changes after `put`, you can't find it again. Use immutable keys (String, Integer, records).
- Java 8 change: long bucket chains become red-black trees (TREEIFY_THRESHOLD = 8, UNTREEIFY = 6, MIN_TREEIFY_CAPACITY = 64).
- Capacity is always a power of 2 so that `hash & (n - 1)` works like `hash % n`.
- HashMap vs Hashtable: Hashtable is synchronized, allows no null key/value, and is legacy. HashMap vs ConcurrentHashMap: see [page 19](19_legacy_and_concurrent.md).
- Iterating and calling `map.remove` inside a for-each throws `ConcurrentModificationException`; use `entrySet().removeIf` or an iterator.
