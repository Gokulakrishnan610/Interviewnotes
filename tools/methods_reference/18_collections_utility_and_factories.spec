@file 18_collections_utility_and_factories.md
# 18 – Collections Utility Class and List.of / Set.of / Map.of

`java.util.Collections` (with an **s**) is a class full of **static helper methods** for collections, just as `Arrays` is for arrays. Don't confuse it with the `Collection` interface.

## 1. Sorting and ordering

@table
@setup List<Integer> list = new ArrayList<>(List.of(5, 2, 8, 1, 9));
static void sort(List list) ;; Natural order (stable merge sort / TimSort) ;; Collections.sort(list); ;; list
+ sort(List list, Comparator c) ;; Your order ;; Collections.sort(list, Collections.reverseOrder()); ;; list
static Comparator reverseOrder() ;; Comparator for descending natural order ;; List<String> s = new ArrayList<>(List.of("b", "c", "a")); s.sort(Collections.reverseOrder()); ;; s
+ reverseOrder(Comparator c) ;; Reverse any comparator ;; List<String> s = new ArrayList<>(List.of("bb", "a", "ccc")); s.sort(Collections.reverseOrder(Comparator.comparing(String::length))); ;; s
static void reverse(List list) ;; Reverse in place ;; Collections.reverse(list); ;; list
static void shuffle(List list) ;; Random order (pass a Random with a seed for repeatable results) ;; Collections.shuffle(list, new Random(42)); ;; list
static void swap(List list, int i, int j) ;; Swap two positions ;; Collections.swap(list, 0, 4); ;; list
static void rotate(List list, int distance) ;; Shift right by distance (negative = left) ;; Collections.rotate(list, 2); ;; list
+ rotate left ;; Negative distance ;; Collections.rotate(list, -1); ;; list
@end

## 2. Searching and counting

@table
@setup List<Integer> list = new ArrayList<>(List.of(5, 2, 8, 2, 9));
static int binarySearch(List list, T key) ;; Index in a SORTED list, O(log n) ;; Collections.binarySearch(List.of(1, 3, 5, 7), 7)
+ binarySearch(List, key, Comparator) ;; List sorted with that comparator ;; Collections.binarySearch(List.of(9, 5, 1), 5, Collections.reverseOrder())
static T max(Collection c) ;; Largest ;; Collections.max(list)
+ max(Collection c, Comparator comp) ;; Largest by your rule ;; Collections.max(List.of("kiwi", "fig", "banana"), Comparator.comparing(String::length))
static T min(Collection c) / min(c, comp) ;; Smallest ;; Collections.min(list)
static int frequency(Collection c, Object o) ;; How many times o appears ;; Collections.frequency(list, 2)
static boolean disjoint(Collection a, Collection b) ;; true if nothing in common ;; Collections.disjoint(list, List.of(1, 3))
static int indexOfSubList(List src, List target) ;; First position of a sub-list ;; Collections.indexOfSubList(List.of(1, 2, 3, 1, 2), List.of(1, 2))
static int lastIndexOfSubList(List src, List target) ;; Last position of a sub-list ;; Collections.lastIndexOfSubList(List.of(1, 2, 3, 1, 2), List.of(1, 2))
+ max on empty ;; Throws ;; Collections.max(new ArrayList<Integer>())
@end

## 3. Filling and copying

@table
@setup List<Integer> list = new ArrayList<>(List.of(1, 2, 3, 4));
static boolean addAll(Collection c, T... elements) ;; Add many values at once ;; Collections.addAll(list, 7, 8, 9); ;; list
static void fill(List list, T obj) ;; Replace every element ;; Collections.fill(list, 0); ;; list
static void copy(List dest, List src) ;; Copy src over the start of dest (dest must be big enough) ;; List<Integer> dest = new ArrayList<>(List.of(9, 9, 9, 9, 9)); Collections.copy(dest, list); ;; dest
+ copy into a too-small list ;; Throws ;; Collections.copy(new ArrayList<Integer>(), list); ;; list
static boolean replaceAll(List list, T oldVal, T newVal) ;; Replace every oldVal with newVal ;; List<String> s = new ArrayList<>(List.of("a", "b", "a")); Collections.replaceAll(s, "a", "z"); ;; s
static List nCopies(int n, T o) ;; Immutable list of n copies ;; Collections.nCopies(3, "ab")
+ nCopies as a starter ;; Modifiable list of 5 zeros ;; new ArrayList<>(Collections.nCopies(5, 0))
@end

## 4. Read-only and empty / single-element collections

@table
@setup List<Integer> list = new ArrayList<>(List.of(1, 2, 3));
static List unmodifiableList(List l) ;; Read-only VIEW (changes to the original show through) ;; List<Integer> ro = Collections.unmodifiableList(list); list.add(4); ;; ro
+ modifying the view ;; Throws ;; Collections.unmodifiableList(list).add(9)
unmodifiableSet / unmodifiableMap / unmodifiableCollection / unmodifiableSortedSet / unmodifiableSortedMap / unmodifiableNavigableSet / unmodifiableNavigableMap ;; Same idea for every type ;; Collections.unmodifiableMap(new HashMap<>(Map.of("a", 1))).put("b", 2)
unmodifiableSequencedCollection / unmodifiableSequencedSet / unmodifiableSequencedMap ;; Java 21 versions ;; Collections.unmodifiableSequencedSet(new LinkedHashSet<>(list)).getFirst()
static List emptyList() / emptySet() / emptyMap() ;; Shared immutable empty collections ;; Collections.emptyList().size()
+ emptyIterator / emptyListIterator / emptyEnumeration / emptySortedSet / emptySortedMap / emptyNavigableSet / emptyNavigableMap ;; Empty versions of the other types ;; Collections.emptyIterator().hasNext()
static List singletonList(T o) ;; Immutable list with one element ;; Collections.singletonList("only")
+ singleton(T o) / singletonMap(K k, V v) ;; One-element Set / Map ;; Collections.singleton(7) + " " + Collections.singletonMap("k", "v")
@end

## 5. Thread-safe wrappers and checked views

@table
@setup List<Integer> list = new ArrayList<>(List.of(1, 2, 3));
static List synchronizedList(List l) ;; Every method locks the list ;; Collections.synchronizedList(list).getClass().getSimpleName()
+ iterating a synchronized list ;; You must still lock it yourself while looping ;; List<Integer> sync = Collections.synchronizedList(list); int sum = 0; synchronized (sync) { for (int x : sync) sum += x; } ;; sum
synchronizedSet / synchronizedMap / synchronizedCollection / synchronizedSortedSet / synchronizedSortedMap / synchronizedNavigableSet / synchronizedNavigableMap ;; Same idea for every type ;; Collections.synchronizedMap(new HashMap<>()).isEmpty()
static List checkedList(List l, Class type) ;; Throws at once if a wrong type sneaks in through raw types ;; List raw = Collections.checkedList(new ArrayList<String>(), String.class); raw.add(42); ;; raw
checkedSet / checkedMap / checkedCollection / checkedQueue / checkedSortedSet / checkedSortedMap / checkedNavigableSet / checkedNavigableMap ;; Same for every type ;; Collections.checkedMap(new HashMap<String, Integer>(), String.class, Integer.class).size()
@end

## 6. Adapters (rare)

@table
@setup List<Integer> list = new ArrayList<>(List.of(1, 2, 3));
static Enumeration enumeration(Collection c) ;; Old-style Enumeration for legacy APIs ;; Collections.enumeration(list).nextElement()
static ArrayList list(Enumeration e) ;; Enumeration → ArrayList ;; Collections.list(new Vector<>(list).elements())
static Queue asLifoQueue(Deque d) ;; View a Deque as a LIFO Queue (offer = push) ;; Queue<Integer> lifo = Collections.asLifoQueue(new ArrayDeque<>()); lifo.offer(1); lifo.offer(2); ;; lifo.poll()
static Set newSetFromMap(Map m) ;; Build a Set from any Map type (e.g. concurrent set) ;; Set<String> s = Collections.newSetFromMap(new java.util.concurrent.ConcurrentHashMap<>()); s.add("x"); ;; s
static SequencedSet newSequencedSetFromMap(SequencedMap m) ;; Same for a SequencedMap (Java 21) ;; Collections.newSequencedSetFromMap(new LinkedHashMap<String, Boolean>()).isEmpty()
@end

## 7. Factory methods: List.of, Set.of, Map.of, copyOf (Java 9+)

They create **unmodifiable** collections: `add`, `remove`, `set`, `put` all throw `UnsupportedOperationException`. They also **reject null**.

@table
@setup List<Integer> src = new ArrayList<>(List.of(1, 2, 3));
static List.of(E... elements) ;; Unmodifiable list ;; List.of(1, 2, 3)
+ List.of(...).add ;; Throws ;; List.of(1).add(2)
+ List.of(null) ;; Nulls not allowed ;; List.of(1, null)
+ List.of().contains(null) ;; Even asking about null throws ;; List.of(1).contains(null)
static List.copyOf(Collection c) ;; Unmodifiable copy (independent of the source) ;; List<Integer> cp = List.copyOf(src); src.add(4); ;; cp
static Set.of(E... elements) ;; Unmodifiable set, iteration order unspecified ;; Set.of(3).contains(3)
+ Set.of(duplicates) ;; Throws ;; Set.of(1, 1)
static Set.copyOf(Collection c) ;; Unmodifiable copy; duplicates are dropped here ;; Set.copyOf(List.of(1, 1, 2)).size()
static Map.of(k, v, ...) / Map.ofEntries / Map.copyOf / Map.entry ;; See page 13 ;; Map.of("a", 1).getOrDefault("b", 0)
Arrays.asList(T...) ;; Fixed-size, backed by the array: set works, add/remove don't, null allowed ;; List<Integer> fixed = Arrays.asList(1, null, 3); fixed.set(0, 9); ;; fixed
Collections.unmodifiableList(l) ;; Read-only view that still sees changes to l ;; List<Integer> view = Collections.unmodifiableList(src); src.add(5); ;; view
Stream.toList() ;; Unmodifiable list from a stream (Java 16) ;; Stream.of(1, 2).toList().getClass().getSimpleName().startsWith("List")
Collectors.toList() ;; Modifiable ArrayList today (not promised) ;; List<Integer> l = Stream.of(1, 2).collect(Collectors.toList()); l.add(3); ;; l
@end

| | `new ArrayList<>(...)` | `Arrays.asList` | `List.of` / `copyOf` | `unmodifiableList` |
|---|---|---|---|---|
| add / remove | yes | no | no | no |
| set(i, x) | yes | **yes** | no | no |
| null elements | yes | yes | **no** | yes |
| Sees later changes to the source | no (copy) | the array, yes | no (copy) | **yes** (view) |

## 8. Interview points
- `Collection` is the root interface; `Collections` is the utility class.
- `Collections.sort` uses TimSort (stable, O(n log n)); it actually calls `list.sort(null)`.
- Unmodifiable view vs immutable copy: `unmodifiableList` still changes when the original changes; `List.copyOf` never does.
- `synchronizedList` makes each call thread-safe, but compound actions (check-then-act, iteration) still need `synchronized (list) { ... }`.
- `Collections.emptyList()` returns a shared immutable instance: cheap to return from methods instead of `null`.
