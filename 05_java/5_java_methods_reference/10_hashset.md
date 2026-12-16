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

Each row below starts from this setup:

```java
List<String> src = List.of("b", "a", "b", "c");
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `new HashSet<>()` | Empty (capacity 16, load factor 0.75) | `new HashSet<String>()` | `[]` |
| `new HashSet<>(Collection c)` | Copy, removing duplicates | `new HashSet<>(src)` | `[a, b, c]` |
| `new HashSet<>(int capacity)` | Choose starting capacity | `new HashSet<String>(64).size()` | `0` |
| `new HashSet<>(int capacity, float loadFactor)` | Capacity and load factor | `new HashSet<String>(64, 0.5f).isEmpty()` | `true` |
| `static HashSet.newHashSet(int n)` | Sized to hold n elements without resizing (Java 19) | `HashSet.<String>newHashSet(100).size()` | `0` |
| `Set.of(...)` | Unmodifiable set (no nulls, no duplicates allowed in the call) | `Set.of("x", "x")` | `throws IllegalArgumentException` |

## 2. Methods

Each row below starts from this setup:

```java
Set<String> set = new HashSet<>(List.of("apple", "banana", "cherry"));
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `boolean add(E e)` | Add; false if it was already there | `set.add("date")` | `true` |
| `add(duplicate)` | Not added | `set.add("apple")` | `false` |
| `add(null)` | One null is allowed | `set.add(null);` | `set.contains(null) = true` |
| `boolean contains(Object o)` | O(1) membership test | `set.contains("banana")` | `true` |
| `boolean remove(Object o)` | Remove; false if absent | `set.remove("apple")` | `true` |
| `remove(absent)` | Not there | `set.remove("kiwi")` | `false` |
| `int size()` | Number of elements | `set.size()` | `3` |
| `boolean isEmpty()` | No elements? | `set.isEmpty()` | `false` |
| `void clear()` | Remove all | `set.clear();` | `set.size() = 0` |
| `boolean addAll(Collection c)` | Union | `Set<Integer> a = new HashSet<>(Set.of(1, 2, 3)); a.addAll(Set.of(3, 4));` | `new TreeSet<>(a) = [1, 2, 3, 4]` |
| `boolean retainAll(Collection c)` | Intersection | `Set<Integer> a = new HashSet<>(Set.of(1, 2, 3)); a.retainAll(Set.of(2, 3, 4));` | `new TreeSet<>(a) = [2, 3]` |
| `boolean removeAll(Collection c)` | Difference | `Set<Integer> a = new HashSet<>(Set.of(1, 2, 3)); a.removeAll(Set.of(2, 3, 4));` | `a = [1]` |
| `boolean containsAll(Collection c)` | Subset test | `set.containsAll(List.of("apple", "cherry"))` | `true` |
| `boolean removeIf(Predicate p)` | Remove matching | `set.removeIf(s -> s.startsWith("b"));` | `new TreeSet<>(set) = [apple, cherry]` |
| `Iterator iterator()` | Order is NOT insertion order and may change after resizing | `Set<Integer> h = new HashSet<>(List.of(30, 10, 20));` | `h = [20, 10, 30]` |
| `void forEach(Consumer c)` | Run code for each | `int[] len = {0}; set.forEach(s -> len[0] += s.length());` | `len[0] = 17` |
| `Stream stream() / parallelStream()` | Streams | `set.stream().filter(s -> s.length() > 5).sorted().toList()` | `[banana, cherry]` |
| `Spliterator spliterator()` | For streams | `set.spliterator().estimateSize()` | `3L` |
| `Object[] toArray() / toArray(T[])` | To array (sort it if you need an order) | `set.toArray(new String[0]).length` | `3` |
| `Object clone()` | Shallow copy | `((HashSet<String>) ((HashSet<String>) set).clone()).size()` | `3` |
| `boolean equals(Object o)` | Same elements, any order, any Set type | `set.equals(Set.of("cherry", "apple", "banana"))` | `true` |
| `int hashCode()` | Sum of the elements' hash codes | `new HashSet<>(List.of(1, 2)).hashCode()` | `3` |
| `String toString()` | [a, b] in iteration order | `new HashSet<>(List.of(2, 1)).toString()` | `"[1, 2]"` |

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
