@file 15_treemap.md
# 15 – TreeMap: Every Method

`TreeMap<K, V>` keeps its keys **sorted** (natural order or a `Comparator`).

- Inside: a **red-black tree** of entries. `get`, `put`, `remove`, `containsKey`, `floorKey`, `ceilingKey`: **O(log n)**.
- Keys are compared with `compareTo`/the comparator (not `equals`/`hashCode`). No `null` keys; null values are fine.
- Implements `NavigableMap` → `SortedMap` → `SequencedMap`. Every [Map method](13_hashmap.md) works too.
- Use it when you need sorted output, the smallest/largest key, or "nearest key" / range queries (bookings, leaderboards, time-series).

## 1. Creating

@table
@setup Map<String, Integer> src = Map.of("banana", 2, "apple", 5, "cherry", 1);
new TreeMap<>() ;; Natural key order ;; new TreeMap<>(src)
new TreeMap<>(Comparator c) ;; Your key order ;; TreeMap<String, Integer> t = new TreeMap<>(Comparator.reverseOrder()); t.putAll(src); ;; t
new TreeMap<>(SortedMap m) ;; Copy with the same comparator ;; TreeMap<String, Integer> r = new TreeMap<>(Comparator.reverseOrder()); r.putAll(src); SortedMap<String, Integer> sm = r; ;; new TreeMap<>(sm).firstKey()
+ put(null key) ;; Not allowed ;; new TreeMap<String, Integer>().put(null, 1)
@end

## 2. Navigation by key

@table
@setup TreeMap<Integer, String> t = new TreeMap<>(Map.of(10, "ten", 20, "twenty", 30, "thirty", 40, "forty"));
K firstKey() / lastKey() ;; Smallest / largest key (throw if empty) ;; t.firstKey() + " " + t.lastKey()
Map.Entry firstEntry() / lastEntry() ;; Smallest / largest entry (null if empty) ;; t.firstEntry() + " " + t.lastEntry()
K floorKey(K k) ;; Largest key ≤ k ;; t.floorKey(25)
Map.Entry floorEntry(K k) ;; Same, as an entry ;; t.floorEntry(25)
K lowerKey(K k) / lowerEntry(K k) ;; Largest key < k (strict) ;; t.lowerKey(20)
K ceilingKey(K k) / ceilingEntry(K k) ;; Smallest key ≥ k ;; t.ceilingKey(25)
K higherKey(K k) / higherEntry(K k) ;; Smallest key > k (strict) ;; t.higherEntry(20)
+ nothing found ;; null ;; t.floorKey(5)
Map.Entry pollFirstEntry() / pollLastEntry() ;; Remove and return smallest / largest ;; t.pollFirstEntry() + " left " + t.keySet()
@end

## 3. Ranges (live views)

@table
@setup TreeMap<Integer, String> t = new TreeMap<>(Map.of(10, "ten", 20, "twenty", 30, "thirty", 40, "forty"));
SortedMap headMap(K to) ;; Keys < to ;; t.headMap(30)
NavigableMap headMap(K to, boolean inclusive) ;; Keys ≤ to ;; t.headMap(30, true)
SortedMap tailMap(K from) ;; Keys ≥ from ;; t.tailMap(30)
NavigableMap tailMap(K from, boolean inclusive) ;; Keys > from ;; t.tailMap(30, false)
SortedMap subMap(K from, K to) ;; from ≤ key < to ;; t.subMap(15, 35)
NavigableMap subMap(K from, boolean fi, K to, boolean ti) ;; Choose both ends ;; t.subMap(10, false, 40, true)
NavigableMap descendingMap() ;; Reverse-order view ;; t.descendingMap()
NavigableSet navigableKeySet() ;; Keys as a NavigableSet ;; t.navigableKeySet().higher(10)
NavigableSet descendingKeySet() ;; Keys largest → smallest ;; t.descendingKeySet()
SortedMap reversed() ;; Same as descendingMap (Java 21) ;; t.reversed().firstKey()
Comparator comparator() ;; null for natural order ;; t.comparator()
+ views are live ;; Clearing a view removes from the map ;; t.headMap(25).clear(); ;; t
@end

## 4. Sequenced and general Map methods

@table
@setup TreeMap<String, Integer> t = new TreeMap<>(Map.of("b", 2, "a", 1, "c", 3));
put / get / remove / containsKey ;; O(log n) ;; t.put("d", 4); ;; t.get("d") + " " + t.containsKey("a")
getOrDefault / putIfAbsent / merge / compute* / replace* / replaceAll ;; Same as HashMap ;; t.merge("a", 10, Integer::sum); ;; t
containsValue ;; O(n) ;; t.containsValue(3)
keySet / values / entrySet ;; Sorted by key ;; t.values()
sequencedKeySet / sequencedValues / sequencedEntrySet ;; Java 21 views ;; t.sequencedKeySet().getLast()
putFirst / putLast ;; Not supported: position comes from the key ;; t.putFirst("z", 0); ;; t
forEach / size / isEmpty / clear / clone / equals / hashCode / toString ;; Usual ;; t.size() + " " + t
@end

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
