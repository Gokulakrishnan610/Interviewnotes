# Java Methods Reference: Arrays, Strings and Every Collection

One page per class, with **every public method**, a one-line explanation, a syntax example and the **real result** of running that example on Java 23. Nothing in the Result column was typed by hand: a script compiles and runs every example and writes the output into the table.

## How to read the tables

| Column | Meaning |
|---|---|
| Method | The signature. A row whose method is repeated is another overload or a special case of the row above |
| What it does | One line in plain words |
| Example | Code you can type. It runs on top of the setup shown just above the table |
| Result | What the example returns. `x = ...` means "after running the example, x holds ...". Strings are in quotes so you can see spaces; `throws X` means the example throws that exception |

Every table starts each row from a fresh setup, so rows don't affect each other.

## Pages

| # | Page | What's inside |
|---|---|---|
| 01 | [Arrays](01_arrays.md) | array basics, every `java.util.Arrays` method, `System.arraycopy`, 2D arrays |
| 02 | [String](02_string.md) | every String method, `String.format` codes, conversions, the String pool |
| 03 | [StringBuilder](03_stringbuilder.md) | every method, capacity growth, why not `+` in loops |
| 04 | [StringBuffer](04_stringbuffer.md) | same API, synchronized; String vs StringBuilder vs StringBuffer |
| 05 | [Character, Integer, Math](05_character_integer_math.md) | char checks and conversions, wrapper methods and caching, every Math method |
| 06 | [Collections overview](06_collections_overview.md) | hierarchy diagram, which class to pick, Big-O table, `Collection`, `SequencedCollection`, `Iterator`, `ListIterator`, Comparator |
| 07 | [ArrayList](07_arraylist.md) | every method, growth, `remove(int)` vs `remove(Object)` |
| 08 | [LinkedList](08_linkedlist.md) | List + Deque methods, queue and stack use |
| 09 | [Vector and Stack](09_vector_and_stack.md) | legacy methods, why `ArrayDeque` replaced `Stack` |
| 10 | [HashSet](10_hashset.md) | every method, set algebra, equals/hashCode |
| 11 | [LinkedHashSet](11_linkedhashset.md) | insertion order, Java 21 sequenced methods |
| 12 | [TreeSet](12_treeset.md) | floor, ceiling, ranges, red-black tree |
| 13 | [HashMap](13_hashmap.md) | every Map method (merge, compute, getOrDefault, ...), Map.Entry, internals |
| 14 | [LinkedHashMap](14_linkedhashmap.md) | access order, LRU cache, SequencedMap |
| 15 | [TreeMap](15_treemap.md) | floorKey, ceilingEntry, headMap, subMap |
| 16 | [PriorityQueue](16_priorityqueue.md) | min/max heap, top-K, merge K lists |
| 17 | [ArrayDeque](17_arraydeque.md) | stack, queue, both ends, sliding window, BFS |
| 18 | [Collections utility and factories](18_collections_utility_and_factories.md) | sort, reverse, frequency, unmodifiable, synchronized, `List.of` / `Set.of` / `Map.of` |
| 19 | [Concurrent and legacy collections](19_legacy_and_concurrent.md) | Hashtable, ConcurrentHashMap, CopyOnWriteArrayList, BlockingQueue |

## How complete is it?

A reflection check lists every public method of each class (`Class.getMethods()`) and confirms its name appears on that class's page. Methods inherited unchanged from an interface (for example `stream()` on every collection) are explained once on the [overview page](06_collections_overview.md) and listed by name on each class page.

## Study order
1. Strings first: 02 → 03 → 04, then 05 (Character tricks come up in every string problem).
2. Arrays: 01.
3. Collections: 06 → 07 → 13 → 10 → 17 → 16 → 12 → 15, then the rest.
4. Before an interview, read only the **Interview points** at the bottom of each page.

To update these pages, edit the `.spec` files in `tools/methods_reference/` and run `python3 tools/methods_reference/gen.py`.
