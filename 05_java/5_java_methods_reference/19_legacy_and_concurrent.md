# 19 – Hashtable, ConcurrentHashMap, CopyOnWriteArrayList, BlockingQueue


When many threads share a collection, the normal classes break (lost updates, `ConcurrentModificationException`, even infinite loops in old HashMap). These are the thread-safe choices.

| Class | How it is thread-safe | Nulls | Use it for |
|---|---|---|---|
| `Hashtable` (legacy) | every method `synchronized` (one lock for all) | none | nothing new; know it for interviews |
| `Collections.synchronizedMap` | wrapper, one lock | as the wrapped map | quick fix for old code |
| `ConcurrentHashMap` | CAS + locking only one bucket at a time; reads don't lock | **none** | shared maps, caches, counters |
| `CopyOnWriteArrayList` | every write copies the whole array | allowed | many reads, very few writes (listeners) |
| `BlockingQueue` (`LinkedBlockingQueue`, `ArrayBlockingQueue`) | locks + conditions; `put` waits when full, `take` waits when empty | none | producer-consumer |

## 1. Hashtable (legacy)

Each row below starts from this setup:

```java
Hashtable<String, Integer> ht = new Hashtable<>(Map.of("a", 1, "b", 2));
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `put / get / remove / containsKey / containsValue / size` | Same as HashMap, but synchronized | `ht.put("c", 3);` | `ht.get("c") + " " + ht.size() = "3 3"` |
| `put(null, v)` | No null keys | `ht.put(null, 1)` | `throws NullPointerException` |
| `put(k, null)` | No null values | `ht.put("x", null)` | `throws NullPointerException` |
| `boolean contains(Object value)` | Old name for containsValue | `ht.contains(2)` | `true` |
| `Enumeration keys() / elements()` | Old-style iteration | `Enumeration<String> k = ht.keys(); int n = 0; while (k.hasMoreElements()) { k.nextElement(); n++; }` | `n = 2` |
| `getOrDefault / putIfAbsent / merge / compute* / replace* / forEach` | Map default methods work too | `ht.merge("a", 10, Integer::sum);` | `ht.get("a") = 11` |
| `keySet / values / entrySet / clone / equals / hashCode / toString / isEmpty / clear / putAll` | Usual | `ht.keySet().size()` | `2` |

## 2. ConcurrentHashMap

All the normal [Map methods](13_hashmap.md) work, and `merge`, `compute`, `computeIfAbsent`, `putIfAbsent` are **atomic**. Iterators never throw `ConcurrentModificationException` (they are weakly consistent).

Each row below starts from this setup:

```java
ConcurrentHashMap<String, Integer> m = new ConcurrentHashMap<>(Map.of("apple", 3, "kiwi", 1, "fig", 8));
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `merge(K, V, BiFunction)` | Atomic counter update (the right way to count from many threads) | `m.merge("apple", 1, Integer::sum);` | `m.get("apple") = 4` |
| `compute / computeIfAbsent / computeIfPresent` | Atomic per key | `m.computeIfAbsent("plum", k -> k.length());` | `m.get("plum") = 4` |
| `putIfAbsent` | Atomic check-then-put | `m.putIfAbsent("apple", 100)` | `3` |
| `put(null, v) or put(k, null)` | Nulls not allowed | `m.put("x", null)` | `throws NullPointerException` |
| `modify while iterating` | Allowed: no ConcurrentModificationException | `for (String k : m.keySet()) m.remove(k);` | `m.isEmpty() = true` |
| `long mappingCount()` | Size as a long (preferred over size() for huge maps) | `m.mappingCount()` | `3L` |
| `boolean contains(Object value)` | Old name for containsValue | `m.contains(8)` | `true` |
| `Enumeration keys() / elements()` | Old-style iteration | `Collections.list(m.keys()).size()` | `3` |
| `static KeySetView newKeySet()` | A concurrent Set | `Set<String> s = ConcurrentHashMap.newKeySet(); s.add("x"); s.add("x");` | `s.size() = 1` |
| `KeySetView keySet(V defaultValue)` | Key set where add(k) puts k → defaultValue | `m.keySet(0).add("new");` | `m.get("new") = 0` |
| `forEach(long parallelism, BiConsumer)` | Parallel bulk forEach (1 = parallel when big enough, Long.MAX_VALUE = sequential) | `java.util.concurrent.atomic.LongAdder total = new java.util.concurrent.atomic.LongAdder(); m.forEach(1, (k, v) -> total.add(v));` | `total.sum() = 12L` |
| `forEachKey / forEachValue / forEachEntry(parallelism, ...)` | Same over keys / values / entries | `StringBuffer sb = new StringBuffer(); m.forEachKey(Long.MAX_VALUE, k -> sb.append(k.charAt(0)));` | `sb.length() = 3` |
| `search(parallelism, BiFunction)` | First non-null result (also searchKeys / searchValues / searchEntries) | `m.search(1, (k, v) -> v > 5 ? k : null)` | `"fig"` |
| `searchKeys / searchValues / searchEntries` | Search over one part | `m.searchValues(1, v -> v < 2 ? v : null)` | `1` |
| `reduce(parallelism, transformer, reducer)` | Map-reduce over entries | `m.reduce(1, (k, v) -> k.length() * v, Integer::sum)` | `43` |
| `reduceValues / reduceKeys / reduceEntries` | Reduce one part | `m.reduceValues(1, Integer::max)` | `8` |
| `reduceValuesToInt / reduceValuesToLong / reduceValuesToDouble` | Reduce to a primitive with a start value | `m.reduceValuesToInt(1, Integer::intValue, 0, Integer::sum)` | `12` |
| `reduceKeysToInt / reduceKeysToLong / reduceKeysToDouble, reduceEntriesToInt / reduceEntriesToLong / reduceEntriesToDouble, reduceToInt / reduceToLong / reduceToDouble` | Same family over keys, entries or (key, value) | `m.reduceKeysToInt(1, String::length, 0, Integer::sum)` | `12` |

## 3. CopyOnWriteArrayList

Every write (`add`, `set`, `remove`) makes a **new copy** of the internal array. Reads and iteration need no lock and see a **snapshot**.

Each row below starts from this setup:

```java
CopyOnWriteArrayList<String> list = new CopyOnWriteArrayList<>(List.of("a", "b", "c"));
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `modify while iterating` | No exception: the loop sees the old snapshot | `for (String s : list) list.add(s.toUpperCase());` | `list = [a, b, c, A, B, C]` |
| `boolean addIfAbsent(E e)` | Add only if missing (atomic) | `list.addIfAbsent("a") + " " + list.addIfAbsent("z")` | `"false true"` |
| `int addAllAbsent(Collection c)` | Add those that are missing; returns how many | `list.addAllAbsent(List.of("b", "x", "y"))` | `2` |
| `iterator.remove()` | Not supported on the snapshot iterator | `Iterator<String> it = list.iterator(); it.next(); it.remove();` | `throws UnsupportedOperationException` |
| `other List methods` | get, set, add, addAll, remove, removeIf, removeAll, retainAll, containsAll, indexOf, lastIndexOf, subList, sort, listIterator, getFirst, getLast, addFirst, addLast, removeFirst, removeLast, reversed, toArray, stream, parallelStream, spliterator: all work (each write copies) | `list.set(0, "A"); list.sort(null);` | `list = [A, b, c]` |

## 4. BlockingQueue (LinkedBlockingQueue / ArrayBlockingQueue)

Each row below starts from this setup:

```java
BlockingQueue<Integer> q = new LinkedBlockingQueue<>(2);
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `void put(E e)` | Add; WAITS while the queue is full | `q.put(1);` | `q = [1]` |
| `E take()` | Remove; WAITS while the queue is empty | `q.put(7);` | `q.take() = 7` |
| `boolean offer(E e)` | Add; false at once if full | `q.offer(1); q.offer(2);` | `q.offer(3) = false` |
| `offer(e, timeout, unit)` | Wait up to a time limit | `q.offer(1); q.offer(2);` | `q.offer(3, 10, TimeUnit.MILLISECONDS) = false` |
| `E poll() / poll(timeout, unit)` | Remove; null if empty (or after waiting) | `q.poll(10, TimeUnit.MILLISECONDS)` | `null` |
| `int remainingCapacity()` | Free slots | `q.offer(5);` | `q.remainingCapacity() = 1` |
| `int drainTo(Collection c)` | Move everything out at once | `q.offer(1); q.offer(2); List<Integer> out = new ArrayList<>(); q.drainTo(out);` | `out + " left " + q = "[1, 2] left []"` |
| `add / addAll / remove / removeIf / removeAll / retainAll / containsAll / element / peek / contains / size / iterator / toArray / stream / parallelStream / spliterator` | Normal Queue / Collection methods | `q.add(4);` | `q.peek() = 4` |
| `add when full` | add throws instead of waiting | `q.add(1); q.add(2); q.add(3);` | `throws IllegalStateException` |

## 5. Practice program: counting words from many threads

```java
import java.util.*;
import java.util.concurrent.*;

public class ConcurrentCount {
    public static void main(String[] args) throws Exception {
        List<String> words = new ArrayList<>();
        for (int i = 0; i < 10_000; i++) words.add(i % 3 == 0 ? "java" : i % 3 == 1 ? "python" : "go");

        Map<String, Integer> unsafe = new HashMap<>();
        ConcurrentHashMap<String, Integer> safe = new ConcurrentHashMap<>();

        ExecutorService pool = Executors.newFixedThreadPool(4);
        List<Callable<Void>> jobs = new ArrayList<>();
        for (int t = 0; t < 4; t++) {
            int start = t * 2500;
            jobs.add(() -> {
                for (String w : words.subList(start, start + 2500)) {
                    safe.merge(w, 1, Integer::sum);
                    unsafe.put(w, unsafe.getOrDefault(w, 0) + 1);   // read-then-write: not atomic
                }
                return null;
            });
        }
        pool.invokeAll(jobs);
        pool.shutdown();

        System.out.println("ConcurrentHashMap: " + new TreeMap<>(safe));
        int total = unsafe.values().stream().mapToInt(Integer::intValue).sum();
        System.out.println("HashMap total = " + total + " (should be 10000; usually less)");

        // producer-consumer with a BlockingQueue
        BlockingQueue<Integer> queue = new ArrayBlockingQueue<>(2);
        Thread producer = new Thread(() -> {
            try { for (int i = 1; i <= 5; i++) queue.put(i); queue.put(-1); } catch (InterruptedException ignored) { }
        });
        producer.start();
        int sum = 0;
        for (int x = queue.take(); x != -1; x = queue.take()) sum += x;
        System.out.println("consumer sum = " + sum);
    }
}
```

Typical output (the HashMap total changes from run to run):

```plaintext
ConcurrentHashMap: {go=3333, java=3334, python=3333}
HashMap total = 9472 (should be 10000; usually less)
consumer sum = 15
```

## 6. Interview points
- HashMap vs Hashtable vs ConcurrentHashMap: not thread-safe / one big lock / fine-grained (bucket-level, CAS) locking with lock-free reads.
- Why does ConcurrentHashMap forbid null? `get(k) == null` must mean "absent"; with concurrency you cannot follow up with `containsKey` safely.
- Java 7 ConcurrentHashMap used 16 **segments**; Java 8+ locks individual buckets (synchronized on the first node) and uses CAS for empty buckets.
- `if (!map.containsKey(k)) map.put(k, v)` is a race even on ConcurrentHashMap; use `putIfAbsent` / `computeIfAbsent`.
- Fail-fast (HashMap, ArrayList iterators throw CME) vs fail-safe / weakly consistent (concurrent collections don't).
- CopyOnWriteArrayList: great for read-mostly lists; terrible for write-heavy ones (O(n) copy per write).
- `put`/`take` block, `offer`/`poll` don't (or wait with a timeout), `add`/`remove` throw.
