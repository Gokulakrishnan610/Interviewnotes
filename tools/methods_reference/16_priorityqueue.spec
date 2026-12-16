@file 16_priorityqueue.md
# 16 – PriorityQueue: Every Method

`PriorityQueue<E>` always gives you the **smallest** element first (a **min-heap**). Pass `Comparator.reverseOrder()` for a **max-heap**.

- Inside: a binary heap stored in an `Object[]`. Parent of index `i` is `(i - 1) / 2`; children are `2i + 1` and `2i + 2`.
- `offer`/`add` and `poll`: **O(log n)** (sift up / sift down). `peek`: **O(1)**. `remove(Object)` and `contains`: O(n).
- Only the **head** is guaranteed to be the minimum. Printing or iterating shows the heap array, which is **not sorted**.
- No `null`. Not synchronized (`PriorityBlockingQueue` is the thread-safe version). Default capacity 11.
- Used for: top-K, K-th largest, merge K sorted lists, Dijkstra, scheduling, running median.

```mermaid
flowchart TB
    a((1)) --> b((3))
    a --> c((2))
    b --> d((7))
    b --> e((4))
    c --> f((5))
```

Array view of this heap: `[1, 3, 2, 7, 4, 5]`. `poll()` returns 1, moves 5 to the root and sifts it down.

## 1. Creating

@table
@setup List<Integer> src = List.of(5, 1, 4, 2, 3);
new PriorityQueue<>() ;; Min-heap, natural order ;; new PriorityQueue<>(src).peek()
new PriorityQueue<>(Comparator c) ;; Your order; reverseOrder() = max-heap ;; PriorityQueue<Integer> max = new PriorityQueue<>(Comparator.reverseOrder()); max.addAll(src); ;; max.peek()
+ lambda comparator ;; Max-heap with a lambda (b - a can overflow; prefer Integer.compare) ;; PriorityQueue<Integer> max = new PriorityQueue<>((a, b) -> Integer.compare(b, a)); max.addAll(src); ;; max.poll()
new PriorityQueue<>(int capacity) ;; Initial capacity ;; new PriorityQueue<Integer>(100).size()
new PriorityQueue<>(int capacity, Comparator c) ;; Both ;; new PriorityQueue<Integer>(10, Comparator.reverseOrder()).comparator() != null
new PriorityQueue<>(Collection c) ;; Heapify a collection in O(n) ;; new PriorityQueue<>(src).size()
new PriorityQueue<>(PriorityQueue / SortedSet) ;; Copy, keeping its comparator ;; PriorityQueue<Integer> max = new PriorityQueue<>(Comparator.reverseOrder()); max.addAll(src); ;; new PriorityQueue<>(max).peek()
+ by a field ;; Heap of arrays, smallest second value first ;; PriorityQueue<int[]> pq = new PriorityQueue<>(Comparator.comparingInt(a -> a[1])); pq.add(new int[] {1, 9}); pq.add(new int[] {2, 3}); ;; pq.peek()
@end

## 2. Methods

@table
@setup PriorityQueue<Integer> pq = new PriorityQueue<>(List.of(5, 1, 4, 2, 3));
@setup PriorityQueue<Integer> empty = new PriorityQueue<>();
boolean offer(E e) ;; Insert, O(log n) ;; pq.offer(0); ;; pq.peek()
boolean add(E e) ;; Same as offer ;; pq.add(9); ;; pq.size()
+ add(null) ;; Not allowed ;; pq.add(null)
E peek() ;; Look at the smallest, O(1); null if empty ;; pq.peek()
E element() ;; Same, but throws if empty ;; empty.element()
E poll() ;; Remove and return the smallest, O(log n); null if empty ;; pq.poll()
+ poll() on empty ;; null ;; empty.poll()
E remove() ;; Same as poll but throws if empty ;; empty.remove()
boolean remove(Object o) ;; Remove one specific element, O(n) ;; pq.remove(4); ;; pq.contains(4)
+ poll until empty ;; The only way to get sorted order ;; StringBuilder sb = new StringBuilder(); while (!pq.isEmpty()) sb.append(pq.poll()); ;; sb
+ printing ;; toString shows the heap array, NOT sorted ;; pq.toString()
boolean contains(Object o) ;; O(n) ;; pq.contains(3)
int size() / isEmpty() / clear() ;; Usual ;; pq.size()
Comparator comparator() ;; null for natural order ;; pq.comparator()
Iterator iterator() / forEach ;; Heap order, not sorted ;; StringBuilder sb = new StringBuilder(); pq.forEach(sb::append); ;; sb
Object[] toArray() / toArray(T[]) ;; Heap array copy ;; pq.toArray()
addAll / removeAll / retainAll / removeIf / containsAll ;; Bulk operations ;; pq.removeIf(x -> x % 2 == 0); ;; pq.peek()
stream / parallelStream / spliterator ;; Streams (unsorted unless you sort) ;; pq.stream().sorted().toList()
equals / hashCode / toString ;; equals is NOT overridden (identity) ;; pq.equals(new PriorityQueue<>(List.of(5, 1, 4, 2, 3)))
@end

## 3. Practice program

```java
import java.util.*;

public class PriorityQueuePractice {
    public static void main(String[] args) {
        // k-th largest: keep a min-heap of size k
        int[] nums = {3, 2, 1, 5, 6, 4};
        int k = 2;
        PriorityQueue<Integer> minHeap = new PriorityQueue<>();
        for (int n : nums) {
            minHeap.offer(n);
            if (minHeap.size() > k) minHeap.poll();
        }
        System.out.println(k + "nd largest = " + minHeap.peek());

        // top 2 frequent words
        Map<String, Integer> freq = new HashMap<>();
        for (String w : "a b a c b a d".split(" ")) freq.merge(w, 1, Integer::sum);
        PriorityQueue<Map.Entry<String, Integer>> byCount =
                new PriorityQueue<>((x, y) -> y.getValue() - x.getValue());
        byCount.addAll(freq.entrySet());
        System.out.println("top: " + byCount.poll().getKey() + ", " + byCount.poll().getKey());

        // tasks by priority, then by name
        record Task(String name, int priority) {}
        PriorityQueue<Task> tasks = new PriorityQueue<>(
                Comparator.comparingInt(Task::priority).thenComparing(Task::name));
        tasks.add(new Task("deploy", 2));
        tasks.add(new Task("bugfix", 1));
        tasks.add(new Task("docs", 3));
        tasks.add(new Task("alert", 1));
        StringJoiner order = new StringJoiner(" ");
        while (!tasks.isEmpty()) order.add(tasks.poll().name());
        System.out.println(order);

        // merge k sorted lists
        List<List<Integer>> lists = List.of(List.of(1, 4, 7), List.of(2, 5), List.of(0, 9));
        PriorityQueue<int[]> heap = new PriorityQueue<>(Comparator.comparingInt(a -> lists.get(a[0]).get(a[1])));
        for (int i = 0; i < lists.size(); i++) heap.add(new int[] {i, 0});
        List<Integer> merged = new ArrayList<>();
        while (!heap.isEmpty()) {
            int[] top = heap.poll();
            merged.add(lists.get(top[0]).get(top[1]));
            if (top[1] + 1 < lists.get(top[0]).size()) heap.add(new int[] {top[0], top[1] + 1});
        }
        System.out.println("merged " + merged);
    }
}
```

Output:

```text
2nd largest = 5
top: a, b
alert bugfix deploy docs
merged [0, 1, 2, 4, 5, 7, 9]
```

## 4. Interview points
- Default is a **min-heap**; for a max-heap use `Comparator.reverseOrder()` or `Collections.reverseOrder()`.
- Printing a PriorityQueue does not show sorted order; only `poll()` gives elements in order.
- Building from a collection is O(n); n separate `offer`s is O(n log n).
- Top-K largest → min-heap of size K (O(n log K)). Top-K smallest → max-heap of size K.
- `(a, b) -> b - a` overflows for large/negative values; `Integer.compare(b, a)` is safe.
