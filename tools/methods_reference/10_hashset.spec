@file 10_hashset.md
# 10 – HashSet: Every Method

`HashSet<E>` stores **unique** elements with **no guaranteed order**.

- Inside, it is a `HashMap<E, Object>`: your element is the key, and a dummy constant `PRESENT` is the value. So everything about HashMap hashing ([page 13](13_hashmap.md)) applies.
- `add`, `remove`, `contains`: **O(1)** on average.
- Uniqueness uses `hashCode()` and `equals()`. If you put your own objects in a set, override **both**.
- Allows one `null`. Not synchronized. Default capacity 16, load factor 0.75.

```mermaid
flowchart LR
    E["add(x)"] --> H["hash = x.hashCode()"] --> B["bucket = hash & (n - 1)"]
    B --> C{"bucket has an equal element?"}
    C -- yes --> F["return false: not added"]
    C -- no --> T["store it, return true"]
```

## 1. Creating

@table
@setup List<String> src = List.of("b", "a", "b", "c");
new HashSet<>() ;; Empty (capacity 16, load factor 0.75) ;; new HashSet<String>()
new HashSet<>(Collection c) ;; Copy, removing duplicates ;; new HashSet<>(src)
new HashSet<>(int capacity) ;; Choose starting capacity ;; new HashSet<String>(64).size()
new HashSet<>(int capacity, float loadFactor) ;; Capacity and load factor ;; new HashSet<String>(64, 0.5f).isEmpty()
static HashSet.newHashSet(int n) ;; Sized to hold n elements without resizing (Java 19) ;; HashSet.<String>newHashSet(100).size()
Set.of(...) ;; Unmodifiable set (no nulls, no duplicates allowed in the call) ;; Set.of("x", "x")
@end

## 2. Methods

@table
@setup Set<String> set = new HashSet<>(List.of("apple", "banana", "cherry"));
boolean add(E e) ;; Add; false if it was already there ;; set.add("date")
+ add(duplicate) ;; Not added ;; set.add("apple")
+ add(null) ;; One null is allowed ;; set.add(null); ;; set.contains(null)
boolean contains(Object o) ;; O(1) membership test ;; set.contains("banana")
boolean remove(Object o) ;; Remove; false if absent ;; set.remove("apple")
+ remove(absent) ;; Not there ;; set.remove("kiwi")
int size() ;; Number of elements ;; set.size()
boolean isEmpty() ;; No elements? ;; set.isEmpty()
void clear() ;; Remove all ;; set.clear(); ;; set.size()
boolean addAll(Collection c) ;; Union ;; Set<Integer> a = new HashSet<>(Set.of(1, 2, 3)); a.addAll(Set.of(3, 4)); ;; new TreeSet<>(a)
boolean retainAll(Collection c) ;; Intersection ;; Set<Integer> a = new HashSet<>(Set.of(1, 2, 3)); a.retainAll(Set.of(2, 3, 4)); ;; new TreeSet<>(a)
boolean removeAll(Collection c) ;; Difference ;; Set<Integer> a = new HashSet<>(Set.of(1, 2, 3)); a.removeAll(Set.of(2, 3, 4)); ;; a
boolean containsAll(Collection c) ;; Subset test ;; set.containsAll(List.of("apple", "cherry"))
boolean removeIf(Predicate p) ;; Remove matching ;; set.removeIf(s -> s.startsWith("b")); ;; new TreeSet<>(set)
Iterator iterator() ;; Order is NOT insertion order and may change after resizing ;; Set<Integer> h = new HashSet<>(List.of(30, 10, 20)); ;; h
void forEach(Consumer c) ;; Run code for each ;; int[] len = {0}; set.forEach(s -> len[0] += s.length()); ;; len[0]
Stream stream() / parallelStream() ;; Streams ;; set.stream().filter(s -> s.length() > 5).sorted().toList()
Spliterator spliterator() ;; For streams ;; set.spliterator().estimateSize()
Object[] toArray() / toArray(T[]) ;; To array (sort it if you need an order) ;; set.toArray(new String[0]).length
Object clone() ;; Shallow copy ;; ((HashSet<String>) ((HashSet<String>) set).clone()).size()
boolean equals(Object o) ;; Same elements, any order, any Set type ;; set.equals(Set.of("cherry", "apple", "banana"))
int hashCode() ;; Sum of the elements' hash codes ;; new HashSet<>(List.of(1, 2)).hashCode()
String toString() ;; [a, b] in iteration order ;; new HashSet<>(List.of(2, 1)).toString()
@end

## 3. Your own objects in a set: why equals and hashCode matter

```java
import java.util.*;

public class SetOfObjects {
    static class NoHash {
        String id;
        NoHash(String id) { this.id = id; }
    }

    static class WithHash {
        String id;
        WithHash(String id) { this.id = id; }
        @Override public boolean equals(Object o) { return o instanceof WithHash w && w.id.equals(id); }
        @Override public int hashCode() { return id.hashCode(); }
    }

    record Point(int x, int y) {}   // records generate equals and hashCode for you

    public static void main(String[] args) {
        Set<NoHash> a = new HashSet<>();
        a.add(new NoHash("S1"));
        a.add(new NoHash("S1"));
        System.out.println("without equals/hashCode: " + a.size());

        Set<WithHash> b = new HashSet<>();
        b.add(new WithHash("S1"));
        b.add(new WithHash("S1"));
        System.out.println("with equals/hashCode:    " + b.size());

        Set<Point> p = new HashSet<>(List.of(new Point(1, 2), new Point(1, 2), new Point(3, 4)));
        System.out.println("records: " + p.size());

        // classic uses
        int[] nums = {4, 1, 4, 2, 1};
        Set<Integer> seen = new HashSet<>();
        for (int n : nums) if (!seen.add(n)) System.out.println("duplicate " + n);

        String s = "programming";
        Set<Character> unique = new LinkedHashSet<>();
        for (char c : s.toCharArray()) unique.add(c);
        System.out.println("unique letters in order: " + unique);
    }
}
```

Output:

```text
without equals/hashCode: 2
with equals/hashCode:    1
records: 2
duplicate 4
duplicate 1
unique letters in order: [p, r, o, g, a, m, i, n]
```

## 4. Interview points
- HashSet is backed by a HashMap (element = key, value = a shared dummy object).
- `add` returns `false` for duplicates: handy for "first repeated element" problems.
- Order is not guaranteed: use `LinkedHashSet` for insertion order or `TreeSet` for sorted order.
- Changing a field used by `hashCode()` **after** adding the object makes it "lost" in the set (`contains` returns false).
- `Set.of(...)` throws on duplicates and nulls, and the result is unmodifiable.
