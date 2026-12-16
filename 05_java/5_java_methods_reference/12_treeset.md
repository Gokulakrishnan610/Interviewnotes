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

Each row below starts from this setup:

```java
List<Integer> src = List.of(30, 10, 20, 10);
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `new TreeSet<>()` | Natural order | `new TreeSet<>(src)` | `[10, 20, 30]` |
| `new TreeSet<>(Comparator c)` | Your order | `TreeSet<Integer> t = new TreeSet<>(Comparator.reverseOrder()); t.addAll(src);` | `t = [30, 20, 10]` |
| `comparator by length` | Same length means "equal": only one kept! | `TreeSet<String> t = new TreeSet<>(Comparator.comparing(String::length)); t.addAll(List.of("aa", "bb", "c"));` | `t = [c, aa]` |
| `new TreeSet<>(SortedSet s)` | Copy with the same comparator | `TreeSet<Integer> desc = new TreeSet<>(Comparator.reverseOrder()); desc.addAll(src); SortedSet<Integer> asSorted = desc; TreeSet<Integer> copy = new TreeSet<>(asSorted);` | `copy = [30, 20, 10]` |
| `add(null)` | null is not allowed | `new TreeSet<Integer>().add(null)` | `throws NullPointerException` |

## 2. Navigation (the reason to use a TreeSet)

Each row below starts from this setup:

```java
TreeSet<Integer> t = new TreeSet<>(List.of(5, 10, 15, 20, 25, 30, 40));
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `E first()` | Smallest | `t.first()` | `5` |
| `E last()` | Largest | `t.last()` | `40` |
| `E floor(E e)` | Largest ≤ e (null if none) | `t.floor(17)` | `15` |
| `floor(exact)` | Equal counts | `t.floor(20)` | `20` |
| `E lower(E e)` | Largest < e (strictly) | `t.lower(20)` | `15` |
| `E ceiling(E e)` | Smallest ≥ e | `t.ceiling(17)` | `20` |
| `E higher(E e)` | Smallest > e (strictly) | `t.higher(20)` | `25` |
| `none found` | Nothing ≤ 1 | `t.floor(1)` | `null` |
| `E pollFirst()` | Remove and return the smallest | `t.pollFirst() + " left " + t` | `"5 left [10, 15, 20, 25, 30, 40]"` |
| `E pollLast()` | Remove and return the largest | `t.pollLast() + " left " + t` | `"40 left [5, 10, 15, 20, 25, 30]"` |
| `first() on empty` | Throws (pollFirst returns null instead) | `new TreeSet<Integer>().first()` | `throws NoSuchElementException` |

## 3. Ranges (views backed by the set)

Each row below starts from this setup:

```java
TreeSet<Integer> t = new TreeSet<>(List.of(5, 10, 15, 20, 25, 30, 40));
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `SortedSet headSet(E to)` | Elements < to | `t.headSet(20)` | `[5, 10, 15]` |
| `NavigableSet headSet(E to, boolean inclusive)` | ≤ to when inclusive | `t.headSet(20, true)` | `[5, 10, 15, 20]` |
| `SortedSet tailSet(E from)` | Elements ≥ from | `t.tailSet(25)` | `[25, 30, 40]` |
| `NavigableSet tailSet(E from, boolean inclusive)` | > from when not inclusive | `t.tailSet(25, false)` | `[30, 40]` |
| `SortedSet subSet(E from, E to)` | from ≤ x < to | `t.subSet(10, 30)` | `[10, 15, 20, 25]` |
| `NavigableSet subSet(E from, boolean fromInc, E to, boolean toInc)` | Choose both ends | `t.subSet(10, false, 30, true)` | `[15, 20, 25, 30]` |
| `views are live` | Removing from the view removes from the set | `t.headSet(15).clear();` | `t = [15, 20, 25, 30, 40]` |
| `count in a range` | How many values in [10, 25]? | `t.subSet(10, true, 25, true).size()` | `4` |
| `NavigableSet descendingSet()` | Reverse-order view | `t.descendingSet()` | `[40, 30, 25, 20, 15, 10, 5]` |
| `Iterator descendingIterator()` | Iterate largest → smallest | `t.descendingIterator().next()` | `40` |
| `SortedSet reversed()` | Same as descendingSet (Java 21) | `t.reversed().getFirst()` | `40` |
| `Comparator comparator()` | The comparator, null for natural order | `t.comparator()` | `null` |

## 4. Other methods

Each row below starts from this setup:

```java
TreeSet<String> t = new TreeSet<>(List.of("pear", "apple", "fig"));
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `boolean add(E e)` | Add in sorted position | `t.add("banana");` | `t = [apple, banana, fig, pear]` |
| `boolean remove(Object o)` | O(log n) | `t.remove("fig");` | `t = [apple, pear]` |
| `boolean contains(Object o)` | O(log n) | `t.contains("apple")` | `true` |
| `E getFirst() / getLast()` | Same as first() / last() (Java 21) | `t.getFirst() + " " + t.getLast()` | `"apple pear"` |
| `E removeFirst() / removeLast()` | Same as pollFirst/pollLast but throw when empty (Java 21) | `t.removeFirst()` | `"apple"` |
| `addFirst / addLast` | Not supported: position comes from sorting | `t.addFirst("zzz");` | `throws UnsupportedOperationException` |
| `size / isEmpty / clear / iterator / forEach` | Usual; iteration is sorted | `String.join(",", t)` | `"apple,fig,pear"` |
| `addAll / removeAll / retainAll / containsAll / removeIf` | Usual bulk operations | `t.removeIf(s -> s.length() > 3);` | `t = [fig]` |
| `stream / parallelStream / spliterator / toArray` | Usual; stream is sorted | `t.stream().map(String::length).toList()` | `[5, 3, 4]` |
| `clone / equals / hashCode / toString` | Usual | `t.equals(Set.of("apple", "fig", "pear"))` | `true` |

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
