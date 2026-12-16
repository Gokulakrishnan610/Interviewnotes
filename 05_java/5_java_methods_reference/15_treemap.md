# 15 – TreeMap: Every Method

`TreeMap<K, V>` keeps its keys **sorted** (natural order or a `Comparator`).

- Inside: a **red-black tree** of entries. `get`, `put`, `remove`, `containsKey`, `floorKey`, `ceilingKey`: **O(log n)**.
- Keys are compared with `compareTo`/the comparator (not `equals`/`hashCode`). No `null` keys; null values are fine.
- Implements `NavigableMap` → `SortedMap` → `SequencedMap`. Every [Map method](13_hashmap.md) works too.
- Use it when you need sorted output, the smallest/largest key, or "nearest key" / range queries (bookings, leaderboards, time-series).

## 1. Creating

Each row below starts from this setup:

```java
Map<String, Integer> src = Map.of("banana", 2, "apple", 5, "cherry", 1);
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `new TreeMap<>()` | Natural key order | `new TreeMap<>(src)` | `{apple=5, banana=2, cherry=1}` |
| `new TreeMap<>(Comparator c)` | Your key order | `TreeMap<String, Integer> t = new TreeMap<>(Comparator.reverseOrder()); t.putAll(src);` | `t = {cherry=1, banana=2, apple=5}` |
| `new TreeMap<>(SortedMap m)` | Copy with the same comparator | `TreeMap<String, Integer> r = new TreeMap<>(Comparator.reverseOrder()); r.putAll(src); SortedMap<String, Integer> sm = r;` | `new TreeMap<>(sm).firstKey() = "cherry"` |
| `put(null key)` | Not allowed | `new TreeMap<String, Integer>().put(null, 1)` | `throws NullPointerException` |

## 2. Navigation by key

Each row below starts from this setup:

```java
TreeMap<Integer, String> t = new TreeMap<>(Map.of(10, "ten", 20, "twenty", 30, "thirty", 40, "forty"));
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `K firstKey() / lastKey()` | Smallest / largest key (throw if empty) | `t.firstKey() + " " + t.lastKey()` | `"10 40"` |
| `Map.Entry firstEntry() / lastEntry()` | Smallest / largest entry (null if empty) | `t.firstEntry() + " " + t.lastEntry()` | `"10=ten 40=forty"` |
| `K floorKey(K k)` | Largest key ≤ k | `t.floorKey(25)` | `20` |
| `Map.Entry floorEntry(K k)` | Same, as an entry | `t.floorEntry(25)` | `20=twenty` |
| `K lowerKey(K k) / lowerEntry(K k)` | Largest key < k (strict) | `t.lowerKey(20)` | `10` |
| `K ceilingKey(K k) / ceilingEntry(K k)` | Smallest key ≥ k | `t.ceilingKey(25)` | `30` |
| `K higherKey(K k) / higherEntry(K k)` | Smallest key > k (strict) | `t.higherEntry(20)` | `30=thirty` |
| `nothing found` | null | `t.floorKey(5)` | `null` |
| `Map.Entry pollFirstEntry() / pollLastEntry()` | Remove and return smallest / largest | `t.pollFirstEntry() + " left " + t.keySet()` | `"10=ten left [20, 30, 40]"` |

## 3. Ranges (live views)

Each row below starts from this setup:

```java
TreeMap<Integer, String> t = new TreeMap<>(Map.of(10, "ten", 20, "twenty", 30, "thirty", 40, "forty"));
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `SortedMap headMap(K to)` | Keys < to | `t.headMap(30)` | `{10=ten, 20=twenty}` |
| `NavigableMap headMap(K to, boolean inclusive)` | Keys ≤ to | `t.headMap(30, true)` | `{10=ten, 20=twenty, 30=thirty}` |
| `SortedMap tailMap(K from)` | Keys ≥ from | `t.tailMap(30)` | `{30=thirty, 40=forty}` |
| `NavigableMap tailMap(K from, boolean inclusive)` | Keys > from | `t.tailMap(30, false)` | `{40=forty}` |
| `SortedMap subMap(K from, K to)` | from ≤ key < to | `t.subMap(15, 35)` | `{20=twenty, 30=thirty}` |
| `NavigableMap subMap(K from, boolean fi, K to, boolean ti)` | Choose both ends | `t.subMap(10, false, 40, true)` | `{20=twenty, 30=thirty, 40=forty}` |
| `NavigableMap descendingMap()` | Reverse-order view | `t.descendingMap()` | `{40=forty, 30=thirty, 20=twenty, 10=ten}` |
| `NavigableSet navigableKeySet()` | Keys as a NavigableSet | `t.navigableKeySet().higher(10)` | `20` |
| `NavigableSet descendingKeySet()` | Keys largest → smallest | `t.descendingKeySet()` | `[40, 30, 20, 10]` |
| `SortedMap reversed()` | Same as descendingMap (Java 21) | `t.reversed().firstKey()` | `40` |
| `Comparator comparator()` | null for natural order | `t.comparator()` | `null` |
| `views are live` | Clearing a view removes from the map | `t.headMap(25).clear();` | `t = {30=thirty, 40=forty}` |

## 4. Sequenced and general Map methods

Each row below starts from this setup:

```java
TreeMap<String, Integer> t = new TreeMap<>(Map.of("b", 2, "a", 1, "c", 3));
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `put / get / remove / containsKey` | O(log n) | `t.put("d", 4);` | `t.get("d") + " " + t.containsKey("a") = "4 true"` |
| `getOrDefault / putIfAbsent / merge / compute* / replace* / replaceAll` | Same as HashMap | `t.merge("a", 10, Integer::sum);` | `t = {a=11, b=2, c=3}` |
| `containsValue` | O(n) | `t.containsValue(3)` | `true` |
| `keySet / values / entrySet` | Sorted by key | `t.values()` | `[1, 2, 3]` |
| `sequencedKeySet / sequencedValues / sequencedEntrySet` | Java 21 views | `t.sequencedKeySet().getLast()` | `"c"` |
| `putFirst / putLast` | Not supported: position comes from the key | `t.putFirst("z", 0);` | `throws UnsupportedOperationException` |
| `forEach / size / isEmpty / clear / clone / equals / hashCode / toString` | Usual | `t.size() + " " + t` | `"3 {a=1, b=2, c=3}"` |

## 5. Practice program

```java
import java.util.*;

public class TreeMapPractice {
    public static void main(String[] args) {
        // 1. word count printed in alphabetical order
        TreeMap<String, Integer> count = new TreeMap<>();
        for (String w : "the cat and the hat and the bat".split(" ")) count.merge(w, 1, Integer::sum);
        System.out.println(count);

        // 2. grade from marks using floorEntry
        TreeMap<Integer, String> grades = new TreeMap<>(Map.of(0, "F", 50, "C", 65, "B", 80, "A", 90, "S"));
        for (int marks : new int[] {45, 65, 79, 95}) {
            System.out.println(marks + " -> " + grades.floorEntry(marks).getValue());
        }

        // 3. meeting room booking: does [start, end) overlap an existing booking?
        TreeMap<Integer, Integer> bookings = new TreeMap<>();   // start -> end
        int[][] requests = {{10, 20}, {15, 25}, {20, 30}, {5, 10}};
        for (int[] r : requests) {
            Map.Entry<Integer, Integer> before = bookings.floorEntry(r[0]);
            Map.Entry<Integer, Integer> after = bookings.ceilingEntry(r[0]);
            boolean ok = (before == null || before.getValue() <= r[0]) && (after == null || after.getKey() >= r[1]);
            if (ok) bookings.put(r[0], r[1]);
            System.out.println(Arrays.toString(r) + (ok ? " booked" : " clashes"));
        }

        // 4. leaderboard: top 2 scores
        TreeMap<Integer, String> board = new TreeMap<>(Comparator.reverseOrder());
        board.put(70, "Anu");
        board.put(95, "Bala");
        board.put(88, "Chitra");
        System.out.println("top 2 " + board.headMap(88, true));
    }
}
```

Output:

```text
{and=2, bat=1, cat=1, hat=1, the=3}
45 -> F
65 -> B
79 -> B
95 -> S
[10, 20] booked
[15, 25] clashes
[20, 30] booked
[5, 10] booked
top 2 {95=Bala, 88=Chitra}
```

## 6. Interview points
- HashMap O(1) unordered; LinkedHashMap O(1) insertion order; TreeMap O(log n) sorted by key.
- TreeMap uses `compareTo`, so two keys that compare as 0 are the same key even if `equals` says otherwise.
- `floorKey`/`ceilingKey` etc. return `null` when nothing matches; `firstKey`/`lastKey` throw on an empty map, `firstEntry`/`lastEntry` return null.
- Sorting a map **by value** needs a stream or a list of entries; TreeMap sorts only by key.
