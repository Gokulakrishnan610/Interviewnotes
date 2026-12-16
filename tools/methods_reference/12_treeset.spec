@file 12_treeset.md
# 12 – TreeSet: Every Method

`TreeSet<E>` keeps unique elements **sorted** (natural order or a `Comparator`).

- Inside: a `TreeMap` (a **red-black tree**, a self-balancing binary search tree). `add`, `remove`, `contains`, `floor`, `ceiling`: **O(log n)**.
- Uniqueness comes from `compareTo` / the comparator (returns 0 → duplicate), **not** from `equals`.
- No `null` (it cannot be compared). Not synchronized.
- Implements `NavigableSet` → `SortedSet` → `SequencedSet`.

```mermaid
flowchart TB
    20((20)) --> 10((10))
    20 --> 30((30))
    10 --> 5((5))
    10 --> 15((15))
    30 --> 25((25))
    30 --> 40((40))
```

In-order walk gives `5 10 15 20 25 30 40`. `floor(17)` walks down and returns `15`; `ceiling(17)` returns `20`.

## 1. Creating

@table
@setup List<Integer> src = List.of(30, 10, 20, 10);
new TreeSet<>() ;; Natural order ;; new TreeSet<>(src)
new TreeSet<>(Comparator c) ;; Your order ;; TreeSet<Integer> t = new TreeSet<>(Comparator.reverseOrder()); t.addAll(src); ;; t
+ comparator by length ;; Same length means "equal": only one kept! ;; TreeSet<String> t = new TreeSet<>(Comparator.comparing(String::length)); t.addAll(List.of("aa", "bb", "c")); ;; t
new TreeSet<>(SortedSet s) ;; Copy with the same comparator ;; TreeSet<Integer> desc = new TreeSet<>(Comparator.reverseOrder()); desc.addAll(src); SortedSet<Integer> asSorted = desc; TreeSet<Integer> copy = new TreeSet<>(asSorted); ;; copy
+ add(null) ;; null is not allowed ;; new TreeSet<Integer>().add(null)
@end

## 2. Navigation (the reason to use a TreeSet)

@table
@setup TreeSet<Integer> t = new TreeSet<>(List.of(5, 10, 15, 20, 25, 30, 40));
E first() ;; Smallest ;; t.first()
E last() ;; Largest ;; t.last()
E floor(E e) ;; Largest ≤ e (null if none) ;; t.floor(17)
+ floor(exact) ;; Equal counts ;; t.floor(20)
E lower(E e) ;; Largest < e (strictly) ;; t.lower(20)
E ceiling(E e) ;; Smallest ≥ e ;; t.ceiling(17)
E higher(E e) ;; Smallest > e (strictly) ;; t.higher(20)
+ none found ;; Nothing ≤ 1 ;; t.floor(1)
E pollFirst() ;; Remove and return the smallest ;; t.pollFirst() + " left " + t
E pollLast() ;; Remove and return the largest ;; t.pollLast() + " left " + t
+ first() on empty ;; Throws (pollFirst returns null instead) ;; new TreeSet<Integer>().first()
@end

## 3. Ranges (views backed by the set)

@table
@setup TreeSet<Integer> t = new TreeSet<>(List.of(5, 10, 15, 20, 25, 30, 40));
SortedSet headSet(E to) ;; Elements < to ;; t.headSet(20)
NavigableSet headSet(E to, boolean inclusive) ;; ≤ to when inclusive ;; t.headSet(20, true)
SortedSet tailSet(E from) ;; Elements ≥ from ;; t.tailSet(25)
NavigableSet tailSet(E from, boolean inclusive) ;; > from when not inclusive ;; t.tailSet(25, false)
SortedSet subSet(E from, E to) ;; from ≤ x < to ;; t.subSet(10, 30)
NavigableSet subSet(E from, boolean fromInc, E to, boolean toInc) ;; Choose both ends ;; t.subSet(10, false, 30, true)
+ views are live ;; Removing from the view removes from the set ;; t.headSet(15).clear(); ;; t
+ count in a range ;; How many values in [10, 25]? ;; t.subSet(10, true, 25, true).size()
NavigableSet descendingSet() ;; Reverse-order view ;; t.descendingSet()
Iterator descendingIterator() ;; Iterate largest → smallest ;; t.descendingIterator().next()
SortedSet reversed() ;; Same as descendingSet (Java 21) ;; t.reversed().getFirst()
Comparator comparator() ;; The comparator, null for natural order ;; t.comparator()
@end

## 4. Other methods

@table
@setup TreeSet<String> t = new TreeSet<>(List.of("pear", "apple", "fig"));
boolean add(E e) ;; Add in sorted position ;; t.add("banana"); ;; t
boolean remove(Object o) ;; O(log n) ;; t.remove("fig"); ;; t
boolean contains(Object o) ;; O(log n) ;; t.contains("apple")
E getFirst() / getLast() ;; Same as first() / last() (Java 21) ;; t.getFirst() + " " + t.getLast()
E removeFirst() / removeLast() ;; Same as pollFirst/pollLast but throw when empty (Java 21) ;; t.removeFirst()
addFirst / addLast ;; Not supported: position comes from sorting ;; t.addFirst("zzz"); ;; t
size / isEmpty / clear / iterator / forEach ;; Usual; iteration is sorted ;; String.join(",", t)
addAll / removeAll / retainAll / containsAll / removeIf ;; Usual bulk operations ;; t.removeIf(s -> s.length() > 3); ;; t
stream / parallelStream / spliterator / toArray ;; Usual; stream is sorted ;; t.stream().map(String::length).toList()
clone / equals / hashCode / toString ;; Usual ;; t.equals(Set.of("apple", "fig", "pear"))
@end

## 5. Practice program

```java
import java.util.*;

public class TreeSetPractice {
    public static void main(String[] args) {
        // nearest available seat / time slot
        TreeSet<Integer> freeSlots = new TreeSet<>(List.of(9, 11, 14, 16));
        int want = 12;
        System.out.println("closest at or after " + want + ": " + freeSlots.ceiling(want));
        System.out.println("closest at or before " + want + ": " + freeSlots.floor(want));

        // k-th largest distinct
        TreeSet<Integer> scores = new TreeSet<>(List.of(88, 92, 75, 92, 60, 99));
        Iterator<Integer> it = scores.descendingIterator();
        it.next();
        System.out.println("2nd highest distinct = " + it.next());

        // sorted unique words, case-insensitive
        TreeSet<String> words = new TreeSet<>(String.CASE_INSENSITIVE_ORDER);
        words.addAll(List.of("Banana", "apple", "APPLE", "cherry"));
        System.out.println(words);

        // contains-duplicate-within-distance-k-and-value-t idea: neighbours in O(log n)
        int[] nums = {1, 5, 9, 4};
        TreeSet<Integer> window = new TreeSet<>();
        for (int n : nums) {
            Integer lo = window.floor(n), hi = window.ceiling(n);
            System.out.println(n + ": neighbours " + lo + " and " + hi);
            window.add(n);
        }
    }
}
```

Output:

```text
closest at or after 12: 14
closest at or before 12: 11
2nd highest distinct = 92
[apple, Banana, cherry]
1: neighbours null and null
5: neighbours 1 and null
9: neighbours 5 and null
4: neighbours 1 and 5
```

## 6. Interview points
- TreeSet is a red-black tree (through TreeMap): O(log n) operations, sorted iteration.
- Duplicates are decided by `compareTo`/comparator returning 0. A comparator that compares only one field silently drops elements that tie on it.
- No null elements. Elements must be `Comparable`, or you must pass a `Comparator` (otherwise `ClassCastException`).
- `floor/ceiling/lower/higher` return `null` when nothing qualifies, so use `Integer`, not `int`, to hold the result.
- HashSet O(1) unordered vs TreeSet O(log n) sorted.
