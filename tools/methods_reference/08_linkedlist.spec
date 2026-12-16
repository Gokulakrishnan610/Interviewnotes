@file 08_linkedlist.md
# 08 – LinkedList: Every Method

`LinkedList<E>` is a **doubly linked list**. Each element sits in a `Node` with `prev` and `next` links; the list remembers `first` and `last`.

- It implements **both** `List` (index methods) and `Deque` (queue / stack methods), so it has the largest set of methods of any collection.
- Adding/removing at either end: O(1). `get(i)`: O(n) (it walks from the nearer end). Allows `null`. Not synchronized.
- `class LinkedList<E> extends AbstractSequentialList<E> implements List<E>, Deque<E>, Cloneable, Serializable`.

```mermaid
flowchart LR
    first([first]) --> A
    A["prev: null | A | next"] <--> B["prev | B | next"] <--> C["prev | C | next: null"]
    last([last]) --> C
```

## 1. Creating

@table
@setup List<String> src = List.of("a", "b");
new LinkedList<>() ;; Empty list ;; new LinkedList<String>()
new LinkedList<>(Collection c) ;; Copy of a collection ;; new LinkedList<>(src)
@end

## 2. List methods (by index)

All the `List` methods from [ArrayList](07_arraylist.md) work here too; they are just O(n) for index access.

@table
@setup LinkedList<String> ll = new LinkedList<>(List.of("a", "b", "c", "b"));
boolean add(E e) ;; Add at the end ;; ll.add("d"); ;; ll
void add(int index, E e) ;; Insert at index (walks to it, then O(1) link) ;; ll.add(1, "X"); ;; ll
boolean addAll(Collection c) / addAll(int, Collection) ;; Add many ;; ll.addAll(1, List.of("p", "q")); ;; ll
E get(int index) ;; Element at index, O(n) ;; ll.get(2)
E set(int index, E e) ;; Replace; returns old ;; ll.set(0, "A")
E remove(int index) ;; Remove at index ;; ll.remove(1)
boolean remove(Object o) ;; Remove first match ;; ll.remove("b"); ;; ll
int indexOf(Object o) / lastIndexOf(Object o) ;; First / last position ;; ll.indexOf("b") + " " + ll.lastIndexOf("b")
boolean contains(Object o) / containsAll(Collection c) ;; Linear search ;; ll.contains("c") + " " + ll.containsAll(List.of("a", "z"))
int size() ;; Count ;; ll.size()
List subList(int from, int to) ;; View of a range ;; ll.subList(1, 3)
ListIterator listIterator(int index) ;; Two-way iterator from index ;; ll.listIterator(2).next()
void sort(Comparator c) ;; Sort (copies to an array, sorts, writes back) ;; ll.sort(null); ;; ll
void replaceAll(UnaryOperator op) ;; Change each ;; ll.replaceAll(s -> s + s); ;; ll
boolean removeIf / removeAll / retainAll ;; Bulk remove ;; ll.removeIf(s -> s.equals("b")); ;; ll
void clear() / isEmpty() ;; Empty it / check ;; ll.clear(); ;; ll.isEmpty()
Object clone() ;; Shallow copy ;; ((LinkedList<String>) ll.clone()).size()
Object[] toArray() / toArray(T[]) ;; To array ;; ll.toArray(new String[0])
toString / equals / hashCode ;; Same rules as every List ;; ll.equals(List.of("a", "b", "c", "b"))
forEach / iterator / stream / parallelStream / spliterator ;; Iterate ;; ll.stream().distinct().toList()
@end

## 3. Both ends: first and last

Each operation comes in two flavours: one **throws** an exception when the list is empty, the other **returns a special value** (`null` / `false`).

| Operation | Throws if empty | Returns null/false |
|---|---|---|
| Insert at front | `addFirst(e)` / `push(e)` | `offerFirst(e)` |
| Insert at end | `addLast(e)` / `add(e)` | `offerLast(e)` / `offer(e)` |
| Remove front | `removeFirst()` / `remove()` / `pop()` | `pollFirst()` / `poll()` |
| Remove end | `removeLast()` | `pollLast()` |
| Look at front | `getFirst()` / `element()` | `peekFirst()` / `peek()` |
| Look at end | `getLast()` | `peekLast()` |

@table
@setup LinkedList<Integer> d = new LinkedList<>(List.of(10, 20, 30));
@setup LinkedList<Integer> empty = new LinkedList<>();
void addFirst(E e) ;; Insert at front ;; d.addFirst(5); ;; d
void addLast(E e) ;; Insert at end ;; d.addLast(40); ;; d
boolean offerFirst(E e) ;; Insert at front, returns true ;; d.offerFirst(1); ;; d
boolean offerLast(E e) ;; Insert at end, returns true ;; d.offerLast(99); ;; d
E getFirst() / getLast() ;; Look at the ends ;; d.getFirst() + " " + d.getLast()
+ getFirst() on empty ;; Throws ;; empty.getFirst()
E peekFirst() / peekLast() ;; Look, null if empty ;; d.peekFirst() + " " + empty.peekLast()
E removeFirst() / removeLast() ;; Remove the ends ;; d.removeFirst() + " " + d.removeLast()
+ removeFirst() on empty ;; Throws ;; empty.removeFirst()
E pollFirst() / pollLast() ;; Remove the ends, null if empty ;; d.pollLast() + " " + empty.pollFirst()
boolean removeFirstOccurrence(Object o) ;; Remove the first match from the front ;; LinkedList<Integer> r = new LinkedList<>(List.of(1, 2, 1, 2)); r.removeFirstOccurrence(2); ;; r
boolean removeLastOccurrence(Object o) ;; Remove the first match from the back ;; LinkedList<Integer> r = new LinkedList<>(List.of(1, 2, 1, 2)); r.removeLastOccurrence(1); ;; r
Iterator descendingIterator() ;; Walk from last to first ;; StringBuilder sb = new StringBuilder(); d.descendingIterator().forEachRemaining(sb::append); ;; sb
LinkedList reversed() ;; Reverse-order view (Java 21) ;; d.reversed()
@end

## 4. Queue methods (FIFO: add at the end, remove from the front)

@table
@setup Queue<String> q = new LinkedList<>(List.of("A", "B", "C"));
@setup Queue<String> empty = new LinkedList<>();
boolean offer(E e) ;; Join the back of the queue ;; q.offer("D"); ;; q
boolean add(E e) ;; Same as offer for LinkedList ;; q.add("D"); ;; q
E poll() ;; Remove the front; null if empty ;; q.poll()
+ poll() on empty ;; null, no exception ;; empty.poll()
E remove() ;; Remove the front; throws if empty ;; empty.remove()
E peek() ;; Look at the front; null if empty ;; q.peek()
E element() ;; Look at the front; throws if empty ;; empty.element()
@end

## 5. Stack methods (LIFO: everything at the front)

@table
@setup Deque<String> st = new LinkedList<>();
void push(E e) ;; Put on top (= addFirst) ;; st.push("a"); st.push("b"); st.push("c"); ;; st
E pop() ;; Take from the top (= removeFirst); throws if empty ;; st.push("a"); st.push("b"); ;; st.pop()
+ pop() on empty ;; NoSuchElementException ;; st.pop()
E peek() ;; Look at the top ;; st.push("x"); ;; st.peek()
@end

## 6. Practice program

```java
import java.util.*;

public class LinkedListPractice {
    public static void main(String[] args) {
        LinkedList<String> playlist = new LinkedList<>(List.of("song1", "song2", "song3"));
        playlist.addFirst("intro");
        playlist.addLast("outro");
        System.out.println(playlist);

        // move through it with a ListIterator: insert and delete while walking (O(1) each)
        ListIterator<String> it = playlist.listIterator();
        while (it.hasNext()) {
            String s = it.next();
            if (s.equals("song2")) it.remove();
            if (s.equals("song1")) it.add("ad");
        }
        System.out.println(playlist);

        // queue: process tasks in arrival order
        Queue<String> tasks = new LinkedList<>();
        tasks.offer("email");
        tasks.offer("call");
        tasks.offer("report");
        StringJoiner order = new StringJoiner(" ");
        while (!tasks.isEmpty()) order.add(tasks.poll());
        System.out.println(order);

        // stack: undo history
        Deque<String> undo = new LinkedList<>();
        undo.push("type A");
        undo.push("type B");
        undo.push("delete");
        System.out.println("undo " + undo.pop() + ", then " + undo.pop() + ", left " + undo);
    }
}
```

Output:

```text
[intro, song1, song2, song3, outro]
[intro, song1, ad, song3, outro]
email call report
undo delete, then type B, left [type A]
```

## 7. Interview points
- Doubly linked: each node stores the element plus two references, so it uses much more memory than ArrayList.
- `get(i)` is O(n): a `for (int i...) list.get(i)` loop over a LinkedList is O(n²). Use for-each / iterator.
- Implements `Deque`, so it can be a queue or a stack. `ArrayDeque` is usually faster for both, but `ArrayDeque` does not allow `null`.
- How do you find the middle / detect a cycle? Those are questions about **your own** node class (slow/fast pointers), not `java.util.LinkedList`.
