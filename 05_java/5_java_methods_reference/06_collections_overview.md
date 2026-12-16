# 06 – Collections Framework: Overview, Collection and Iterator

Before learning each class, learn the **interfaces**: every method of `Collection` works on every List, Set and Queue, so you learn it once.

## 1. The family tree

```mermaid
classDiagram
    Iterable <|-- Collection
    Collection <|-- SequencedCollection
    Collection <|-- Set
    Collection <|-- Queue
    SequencedCollection <|-- List
    SequencedCollection <|-- Deque
    Queue <|-- Deque
    Set <|-- SortedSet
    SortedSet <|-- NavigableSet
    List <|.. ArrayList
    List <|.. LinkedList
    Deque <|.. LinkedList
    List <|.. Vector
    Vector <|-- Stack
    Set <|.. HashSet
    HashSet <|-- LinkedHashSet
    NavigableSet <|.. TreeSet
    Queue <|.. PriorityQueue
    Deque <|.. ArrayDeque
```

```mermaid
classDiagram
    Map <|-- SequencedMap
    Map <|-- SortedMap
    SortedMap <|-- NavigableMap
    Map <|.. HashMap
    HashMap <|-- LinkedHashMap
    NavigableMap <|.. TreeMap
    Map <|.. Hashtable
    Map <|.. ConcurrentHashMap
```

`Map` is **not** a `Collection` (it holds key-value pairs), but it is part of the framework.

## 2. Which one do I pick?

| Need | Use | Page |
|---|---|---|
| A growable array, fast get(i) | `ArrayList` | [07](07_arraylist.md) |
| Many inserts/removes at both ends | `ArrayDeque` (or `LinkedList`) | [17](17_arraydeque.md), [08](08_linkedlist.md) |
| Stack (LIFO) | `ArrayDeque` with push/pop (not the old `Stack`) | [17](17_arraydeque.md), [09](09_vector_and_stack.md) |
| Queue (FIFO) | `ArrayDeque` / `LinkedList` with offer/poll | [17](17_arraydeque.md) |
| Always get the smallest/largest first | `PriorityQueue` | [16](16_priorityqueue.md) |
| Unique items, order doesn't matter | `HashSet` | [10](10_hashset.md) |
| Unique items, keep insertion order | `LinkedHashSet` | [11](11_linkedhashset.md) |
| Unique items, sorted, floor/ceiling | `TreeSet` | [12](12_treeset.md) |
| Key → value lookup | `HashMap` | [13](13_hashmap.md) |
| Key → value, keep insertion order / LRU cache | `LinkedHashMap` | [14](14_linkedhashmap.md) |
| Key → value, sorted keys, range queries | `TreeMap` | [15](15_treemap.md) |
| Sort, reverse, shuffle, max, unmodifiable, synchronized | `Collections` utility | [18](18_collections_utility_and_factories.md) |
| Many threads | `ConcurrentHashMap`, `CopyOnWriteArrayList`, `BlockingQueue` | [19](19_legacy_and_concurrent.md) |

## 3. Time complexity cheat sheet

| Class | add | remove | get / contains | Ordered? | Nulls? |
|---|---|---|---|---|---|
| `ArrayList` | O(1) amortised at end, O(n) middle | O(n) | get(i) O(1), contains O(n) | insertion | yes |
| `LinkedList` | O(1) at ends | O(1) at ends, O(n) by value | get(i) O(n) | insertion | yes |
| `ArrayDeque` | O(1) at ends | O(1) at ends | contains O(n) | insertion | **no** |
| `PriorityQueue` | O(log n) | poll O(log n), remove(x) O(n) | peek O(1) | heap (only head is sorted) | **no** |
| `HashSet` / `HashMap` | O(1) average | O(1) | O(1) | none | one null key |
| `LinkedHashSet` / `LinkedHashMap` | O(1) | O(1) | O(1) | insertion (or access) | one null key |
| `TreeSet` / `TreeMap` | O(log n) | O(log n) | O(log n) | sorted | **no null keys** |

## 4. Collection interface: methods every List, Set and Queue has

Examples use an `ArrayList`, but the same calls work on any collection.

Each row below starts from this setup:

```java
Collection<String> c = new ArrayList<>(List.of("a", "b", "c"));
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `boolean add(E e)` | Add one element; returns false if not added (e.g. Set duplicate) | `c.add("d")` | `true` |
| `add on a Set` | Duplicate → false | `new HashSet<>(List.of("a")).add("a")` | `false` |
| `boolean addAll(Collection c)` | Add every element of another collection | `c.addAll(List.of("x", "y"));` | `c = [a, b, c, x, y]` |
| `boolean remove(Object o)` | Remove one matching element | `c.remove("b");` | `c = [a, c]` |
| `boolean removeAll(Collection c)` | Remove every element that is in c | `c.removeAll(List.of("a", "c"));` | `c = [b]` |
| `boolean retainAll(Collection c)` | Keep only elements that are in c (intersection) | `c.retainAll(List.of("b", "z"));` | `c = [b]` |
| `boolean removeIf(Predicate p)` | Remove all elements matching a condition (Java 8) | `Collection<Integer> n = new ArrayList<>(List.of(1, 2, 3, 4, 5, 6)); n.removeIf(x -> x % 2 == 0);` | `n = [1, 3, 5]` |
| `boolean contains(Object o)` | Is it inside? (uses equals) | `c.contains("b")` | `true` |
| `boolean containsAll(Collection c)` | Are all of them inside? | `c.containsAll(List.of("a", "c"))` | `true` |
| `int size()` | Number of elements | `c.size()` | `3` |
| `boolean isEmpty()` | size() == 0 | `c.isEmpty()` | `false` |
| `void clear()` | Remove everything | `c.clear();` | `c = []` |
| `Object[] toArray()` | Copy into an Object[] | `c.toArray()` | `[a, b, c]` |
| `T[] toArray(T[] a)` | Copy into a typed array | `c.toArray(new String[0])` | `[a, b, c]` |
| `T[] toArray(IntFunction gen)` | Typed array via constructor reference (Java 11) | `c.toArray(String[]::new)` | `[a, b, c]` |
| `Iterator<E> iterator()` | Walk through the elements | `c.iterator().next()` | `"a"` |
| `void forEach(Consumer action)` | Run code for each element (from Iterable) | `StringBuilder sb = new StringBuilder(); c.forEach(sb::append);` | `sb = "abc"` |
| `Stream<E> stream()` | Stream for filter/map/collect | `c.stream().map(String::toUpperCase).toList()` | `[A, B, C]` |
| `Stream<E> parallelStream()` | Stream that may use many threads | `c.parallelStream().count()` | `3L` |
| `Spliterator<E> spliterator()` | Splittable iterator used by streams | `c.spliterator().estimateSize()` | `3L` |
| `boolean equals(Object o)` | Lists: same elements in same order. Sets: same elements | `List.of(1, 2).equals(new ArrayList<>(List.of(1, 2)))` | `true` |
| `int hashCode()` | Consistent with equals | `List.of(1, 2).hashCode() == new ArrayList<>(List.of(1, 2)).hashCode()` | `true` |

## 5. SequencedCollection (Java 21): first and last for every ordered collection

`List`, `Deque`, `LinkedHashSet`, `TreeSet` (and `SequencedMap` for maps) now share these methods.

Each row below starts from this setup:

```java
List<Integer> list = new ArrayList<>(List.of(10, 20, 30));
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `E getFirst()` | First element (throws if empty) | `list.getFirst()` | `10` |
| `E getLast()` | Last element | `list.getLast()` | `30` |
| `void addFirst(E e)` | Insert at the front | `list.addFirst(5);` | `list = [5, 10, 20, 30]` |
| `void addLast(E e)` | Insert at the end | `list.addLast(40);` | `list = [10, 20, 30, 40]` |
| `E removeFirst()` | Remove and return the first | `list.removeFirst()` | `10` |
| `E removeLast()` | Remove and return the last | `list.removeLast()` | `30` |
| `SequencedCollection reversed()` | Reverse-order VIEW (no copy) | `list.reversed()` | `[30, 20, 10]` |
| `getFirst on empty` | Empty → NoSuchElementException | `new ArrayList<Integer>().getFirst()` | `throws NoSuchElementException` |

## 6. Iterator and ListIterator

Each row below starts from this setup:

```java
List<String> list = new ArrayList<>(List.of("a", "b", "c", "d"));
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `boolean hasNext()` | Is there another element? | `list.iterator().hasNext()` | `true` |
| `E next()` | Move forward and return the element | `Iterator<String> it = list.iterator(); it.next();` | `it.next() = "b"` |
| `void remove()` | Remove the element last returned by next() (the SAFE way to remove while looping) | `Iterator<String> it = list.iterator(); while (it.hasNext()) if (it.next().equals("b")) it.remove();` | `list = [a, c, d]` |
| `void forEachRemaining(Consumer a)` | Run code for all remaining elements | `Iterator<String> it = list.iterator(); it.next(); StringBuilder sb = new StringBuilder(); it.forEachRemaining(sb::append);` | `sb = "bcd"` |
| `next() past the end` | No more elements | `Iterator<String> it = List.of("x").iterator(); it.next(); it.next();` | `throws NoSuchElementException` |
| `ListIterator listIterator()` | Iterator that can also go backwards and modify (Lists only) | `list.listIterator().nextIndex()` | `0` |
| `listIterator(int index)` | Start at an index | `list.listIterator(4).hasPrevious()` | `true` |
| `boolean hasPrevious() / E previous()` | Walk backwards | `ListIterator<String> li = list.listIterator(list.size()); StringBuilder sb = new StringBuilder(); while (li.hasPrevious()) sb.append(li.previous());` | `sb = "dcba"` |
| `int nextIndex() / previousIndex()` | Index of the element next() / previous() would return | `ListIterator<String> li = list.listIterator(); li.next();` | `li.nextIndex() + " " + li.previousIndex() = "1 0"` |
| `void set(E e)` | Replace the element last returned | `ListIterator<String> li = list.listIterator(); while (li.hasNext()) li.set(li.next().toUpperCase());` | `list = [A, B, C, D]` |
| `void add(E e)` | Insert before the cursor | `ListIterator<String> li = list.listIterator(); li.next(); li.add("NEW");` | `list = [a, NEW, b, c, d]` |

## 7. ConcurrentModificationException

```java
import java.util.*;

public class RemoveWhileLooping {
    public static void main(String[] args) {
        List<Integer> nums = new ArrayList<>(List.of(1, 2, 3, 4, 5, 6));
        try {
            for (Integer n : nums) {               // for-each uses an iterator inside
                if (n % 2 == 0) nums.remove(n);    // changes the list behind the iterator's back
            }
        } catch (ConcurrentModificationException e) {
            System.out.println("for-each + remove -> " + e.getClass().getSimpleName());
        }

        nums = new ArrayList<>(List.of(1, 2, 3, 4, 5, 6));
        Iterator<Integer> it = nums.iterator();
        while (it.hasNext()) if (it.next() % 2 == 0) it.remove();
        System.out.println("iterator.remove -> " + nums);

        nums = new ArrayList<>(List.of(1, 2, 3, 4, 5, 6));
        nums.removeIf(n -> n % 2 == 0);
        System.out.println("removeIf        -> " + nums);

        nums = new ArrayList<>(List.of(1, 2, 3, 4, 5, 6));
        for (int i = nums.size() - 1; i >= 0; i--) if (nums.get(i) % 2 == 0) nums.remove(i);
        System.out.println("backwards loop  -> " + nums);
    }
}
```

Output:

```text
for-each + remove -> ConcurrentModificationException
iterator.remove -> [1, 3, 5]
removeIf        -> [1, 3, 5]
backwards loop  -> [1, 3, 5]
```

Collections in `java.util` are **fail-fast**: each keeps a `modCount`, and the iterator throws if the count changed by anything other than the iterator itself. Concurrent collections (`ConcurrentHashMap`, `CopyOnWriteArrayList`) are **fail-safe**/weakly consistent instead.

## 8. Comparable vs Comparator (needed for sorting and Tree/Priority collections)

Each row below starts from this setup:

```java
List<String> names = new ArrayList<>(List.of("Ravi", "anu", "Bala", "Kumar"));
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `Comparable.compareTo (natural order)` | Built into the class (String, Integer, ...) | `List<String> s = new ArrayList<>(names); Collections.sort(s);` | `s = [Bala, Kumar, Ravi, anu]` |
| `Comparator.naturalOrder()` | Same natural order, as a Comparator | `List<String> s = new ArrayList<>(names); s.sort(Comparator.naturalOrder());` | `s = [Bala, Kumar, Ravi, anu]` |
| `Comparator.reverseOrder()` | Natural order reversed | `List<String> s = new ArrayList<>(names); s.sort(Comparator.reverseOrder());` | `s = [anu, Ravi, Kumar, Bala]` |
| `Comparator.comparing(keyExtractor)` | Sort by a key | `List<String> s = new ArrayList<>(names); s.sort(Comparator.comparing(String::length));` | `s = [anu, Ravi, Bala, Kumar]` |
| `Comparator.comparingInt(ToIntFunction)` | Key is an int (no boxing) | `List<String> s = new ArrayList<>(names); s.sort(Comparator.comparingInt(String::length).reversed());` | `s = [Kumar, Ravi, Bala, anu]` |
| `thenComparing(...)` | Tie-breaker | `List<String> s = new ArrayList<>(names); s.sort(Comparator.comparingInt(String::length).thenComparing(Comparator.reverseOrder()));` | `s = [anu, Ravi, Bala, Kumar]` |
| `String.CASE_INSENSITIVE_ORDER` | Ignore case | `List<String> s = new ArrayList<>(names); s.sort(String.CASE_INSENSITIVE_ORDER);` | `s = [anu, Bala, Kumar, Ravi]` |
| `Comparator.nullsFirst / nullsLast` | Decide where nulls go | `List<String> s = new ArrayList<>(Arrays.asList("b", null, "a")); s.sort(Comparator.nullsLast(Comparator.naturalOrder()));` | `s = [a, b, null]` |
| `lambda (a, b) -> ...` | Any rule you want (negative = a first) | `List<String> s = new ArrayList<>(names); s.sort((a, b) -> Character.compare(a.charAt(a.length() - 1), b.charAt(b.length() - 1)));` | `s = [Bala, Ravi, Kumar, anu]` |
