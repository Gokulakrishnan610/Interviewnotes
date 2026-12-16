# 11 – LinkedHashSet: Every Method

`LinkedHashSet<E>` is a `HashSet` that **remembers insertion order**.

- Inside: a `LinkedHashMap` (hash table + a doubly linked list running through all entries).
- Same O(1) `add`/`remove`/`contains` as HashSet, a little more memory.
- Re-adding an element that is already there does **not** change its position.
- Java 21 made it a `SequencedSet`: `getFirst`, `getLast`, `addFirst`, `addLast`, `removeFirst`, `removeLast`, `reversed`.

## 1. Creating

Each row below starts from this setup:

```java
List<Integer> src = List.of(3, 1, 3, 2);
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `new LinkedHashSet<>()` | Empty | `new LinkedHashSet<Integer>()` | `[]` |
| `new LinkedHashSet<>(Collection c)` | Copy: duplicates removed, first-seen order kept | `new LinkedHashSet<>(src)` | `[3, 1, 2]` |
| `new LinkedHashSet<>(int capacity) / (int capacity, float loadFactor)` | Sizing | `new LinkedHashSet<Integer>(32, 0.75f).size()` | `0` |
| `static LinkedHashSet.newLinkedHashSet(int n)` | Sized for n elements (Java 19). Careful: the inherited HashSet.newHashSet would give a plain HashSet | `LinkedHashSet.<Integer>newLinkedHashSet(50).isEmpty()` | `true` |

## 2. Methods

Each row below starts from this setup:

```java
LinkedHashSet<String> s = new LinkedHashSet<>(List.of("c", "a", "b"));
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `boolean add(E e)` | Add at the end of the order | `s.add("d");` | `s = [c, a, b, d]` |
| `add(existing)` | Already present: position unchanged | `s.add("c");` | `s = [c, a, b]` |
| `boolean remove(Object o)` | Remove | `s.remove("a");` | `s = [c, b]` |
| `boolean contains(Object o)` | O(1) | `s.contains("b")` | `true` |
| `E getFirst() / getLast()` | Oldest / newest element (Java 21) | `s.getFirst() + " " + s.getLast()` | `"c b"` |
| `void addFirst(E e)` | Put at the front; MOVES it if already present (Java 21) | `s.addFirst("b");` | `s = [b, c, a]` |
| `void addLast(E e)` | Put at the end; moves it if present (Java 21) | `s.addLast("c");` | `s = [a, b, c]` |
| `E removeFirst() / removeLast()` | Remove oldest / newest (Java 21) | `s.removeFirst() + " " + s.removeLast()` | `"c b"` |
| `SequencedSet reversed()` | Reverse-order view (Java 21) | `s.reversed()` | `[b, a, c]` |
| `iterator / forEach / stream` | Always insertion order | `String.join("", s)` | `"cab"` |
| `size / isEmpty / clear` | As in HashSet | `s.size()` | `3` |
| `addAll / removeAll / retainAll / containsAll / removeIf` | As in HashSet, order kept | `s.retainAll(List.of("b", "c"));` | `s = [c, b]` |
| `toArray / clone / equals / hashCode / toString / spliterator / parallelStream` | As in HashSet | `s.equals(Set.of("a", "b", "c"))` | `true` |

## 3. Practice program

```java
import java.util.*;

public class LinkedHashSetPractice {
    public static void main(String[] args) {
        // remove duplicates but keep the first occurrence order
        List<Integer> withDupes = List.of(5, 3, 5, 1, 3, 9);
        System.out.println(new ArrayList<>(new LinkedHashSet<>(withDupes)));

        // first non-repeating character
        String s = "swiss";
        LinkedHashSet<Character> once = new LinkedHashSet<>();
        Set<Character> many = new HashSet<>();
        for (char c : s.toCharArray()) {
            if (many.contains(c)) continue;
            if (!once.add(c)) { once.remove(c); many.add(c); }
        }
        System.out.println("first unique in " + s + " = " + once.getFirst());

        // recently viewed items: move to the end on every view, keep the last 3
        LinkedHashSet<String> recent = new LinkedHashSet<>();
        for (String item : List.of("phone", "laptop", "phone", "watch", "tv")) {
            recent.addLast(item);
            if (recent.size() > 3) recent.removeFirst();
        }
        System.out.println("recent " + recent + ", newest first " + recent.reversed());
    }
}
```

Output:

```text
[5, 3, 1, 9]
first unique in swiss = w
recent [phone, watch, tv], newest first [tv, watch, phone]
```

## 4. Interview points
- HashSet: no order. LinkedHashSet: insertion order. TreeSet: sorted order.
- `add` of an existing element keeps the old position; Java 21 `addFirst`/`addLast` move it.
- `equals` ignores order: a LinkedHashSet equals a HashSet with the same elements.
