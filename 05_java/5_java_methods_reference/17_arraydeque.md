# 17 – ArrayDeque: Every Method

`ArrayDeque<E>` is a **double-ended queue** on a circular (ring) array. It is the recommended class for both **stacks** and **queues**.

- `head` and `tail` indexes move around a circular array; when full it doubles (if small) or grows by 50%.
- Add/remove at either end: **O(1)** amortised. No index access (`get(i)` does not exist). `contains`/`remove(Object)`: O(n).
- **No `null`** elements (null is used internally to mean "empty slot"). Not synchronized.
- Faster than `Stack` (no locking) and than `LinkedList` (no node objects, better cache use).

```mermaid
flowchart LR
    subgraph ring[circular array, capacity 8]
        s0[" "] --- s1[" "] --- s2[A] --- s3[B] --- s4[C] --- s5[" "] --- s6[" "] --- s7[" "]
    end
    head([head = 2]) --> s2
    tail([tail = 5: next free slot]) --> s5
```

## 1. Creating

Each row below starts from this setup:

```java
List<Integer> src = List.of(1, 2, 3);
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `new ArrayDeque<>()` | Empty (room for 16) | `new ArrayDeque<Integer>()` | `[]` |
| `new ArrayDeque<>(int numElements)` | Room for n elements | `new ArrayDeque<Integer>(1000).size()` | `0` |
| `new ArrayDeque<>(Collection c)` | Copy | `new ArrayDeque<>(src)` | `[1, 2, 3]` |
| `add(null)` | Not allowed | `new ArrayDeque<Integer>().add(null)` | `throws NullPointerException` |

## 2. As a STACK (LIFO): push, pop, peek

Each row below starts from this setup:

```java
Deque<Integer> st = new ArrayDeque<>(); st.push(1); st.push(2); st.push(3);
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `void push(E e)` | Put on top (= addFirst) | `st.push(4);` | `st = [4, 3, 2, 1]` |
| `E pop()` | Remove the top (= removeFirst); throws if empty | `st.pop()` | `3` |
| `E peek()` | Look at the top; null if empty | `st.peek()` | `3` |
| `iteration order` | Top → bottom (opposite of java.util.Stack) | `String.valueOf(st)` | `"[3, 2, 1]"` |
| `pop() on empty` | NoSuchElementException | `new ArrayDeque<Integer>().pop()` | `throws NoSuchElementException` |

## 3. As a QUEUE (FIFO): offer, poll, peek

Each row below starts from this setup:

```java
Queue<String> q = new ArrayDeque<>(List.of("A", "B", "C"));
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `boolean offer(E e)` | Join the back | `q.offer("D");` | `q = [A, B, C, D]` |
| `boolean add(E e)` | Same; throws only on null | `q.add("D");` | `q = [A, B, C, D]` |
| `E poll()` | Leave from the front; null if empty | `q.poll()` | `"A"` |
| `E remove()` | Same; throws if empty | `q.remove()` | `"A"` |
| `E peek()` | Look at the front; null if empty | `q.peek()` | `"A"` |
| `E element()` | Same; throws if empty | `q.element()` | `"A"` |

## 4. Both ends (Deque methods)

| | Throws if empty | Returns null / false |
|---|---|---|
| Insert front | `addFirst(e)` | `offerFirst(e)` |
| Insert back | `addLast(e)` | `offerLast(e)` |
| Remove front | `removeFirst()` | `pollFirst()` |
| Remove back | `removeLast()` | `pollLast()` |
| Look front | `getFirst()` | `peekFirst()` |
| Look back | `getLast()` | `peekLast()` |

Each row below starts from this setup:

```java
ArrayDeque<Integer> d = new ArrayDeque<>(List.of(10, 20, 30));
ArrayDeque<Integer> empty = new ArrayDeque<>();
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `void addFirst(E e) / addLast(E e)` | Insert at an end | `d.addFirst(5); d.addLast(40);` | `d = [5, 10, 20, 30, 40]` |
| `boolean offerFirst(E e) / offerLast(E e)` | Insert, return true | `d.offerFirst(1); d.offerLast(99);` | `d = [1, 10, 20, 30, 99]` |
| `E getFirst() / getLast()` | Look; throw if empty | `d.getFirst() + " " + d.getLast()` | `"10 30"` |
| `E peekFirst() / peekLast()` | Look; null if empty | `d.peekLast() + " " + empty.peekFirst()` | `"30 null"` |
| `E removeFirst() / removeLast()` | Remove; throw if empty | `d.removeFirst() + " " + d.removeLast()` | `"10 30"` |
| `removeLast() on empty` | Throws | `empty.removeLast()` | `throws NoSuchElementException` |
| `E pollFirst() / pollLast()` | Remove; null if empty | `d.pollFirst() + " " + empty.pollLast()` | `"10 null"` |
| `boolean removeFirstOccurrence / removeLastOccurrence(Object o)` | Remove the first match from the front / back | `ArrayDeque<Integer> r = new ArrayDeque<>(List.of(1, 2, 1, 2)); r.removeLastOccurrence(1);` | `r = [1, 2, 2]` |
| `Iterator descendingIterator()` | Back → front | `StringBuilder sb = new StringBuilder(); d.descendingIterator().forEachRemaining(sb::append);` | `sb = "302010"` |
| `Deque reversed()` | Reverse view (Java 21) | `d.reversed()` | `[30, 20, 10]` |

## 5. Other methods

Each row below starts from this setup:

```java
ArrayDeque<Integer> d = new ArrayDeque<>(List.of(4, 1, 3, 1));
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `boolean contains(Object o)` | O(n) | `d.contains(3)` | `true` |
| `boolean remove(Object o)` | Remove first match, O(n) | `d.remove(1);` | `d = [4, 3, 1]` |
| `int size() / isEmpty() / clear()` | Usual | `d.size()` | `4` |
| `iterator / forEach` | Front → back | `StringBuilder sb = new StringBuilder(); d.forEach(sb::append);` | `sb = "4131"` |
| `addAll / removeAll / retainAll / removeIf / containsAll` | Bulk operations | `d.removeIf(x -> x == 1);` | `d = [4, 3]` |
| `toArray / stream / parallelStream / spliterator` | Usual | `d.stream().mapToInt(Integer::intValue).sum()` | `9` |
| `ArrayDeque clone()` | Shallow copy | `d.clone()` | `[4, 1, 3, 1]` |
| `equals / hashCode / toString` | equals is NOT overridden (identity) | `d.equals(new ArrayDeque<>(List.of(4, 1, 3, 1)))` | `false` |

## 6. Practice program

```java
import java.util.*;

public class ArrayDequePractice {
    public static void main(String[] args) {
        // sliding window maximum with a monotonic deque of indexes
        int[] nums = {1, 3, -1, -3, 5, 3, 6, 7};
        int k = 3;
        Deque<Integer> dq = new ArrayDeque<>();
        List<Integer> maxes = new ArrayList<>();
        for (int i = 0; i < nums.length; i++) {
            if (!dq.isEmpty() && dq.peekFirst() <= i - k) dq.pollFirst();       // out of window
            while (!dq.isEmpty() && nums[dq.peekLast()] < nums[i]) dq.pollLast(); // smaller ones are useless
            dq.offerLast(i);
            if (i >= k - 1) maxes.add(nums[dq.peekFirst()]);
        }
        System.out.println("window max " + maxes);

        // BFS on a grid: shortest steps from top-left to bottom-right
        int[][] grid = {{0, 0, 1}, {1, 0, 1}, {1, 0, 0}};
        int n = grid.length;
        int[][] dist = new int[n][n];
        for (int[] row : dist) Arrays.fill(row, -1);
        Deque<int[]> queue = new ArrayDeque<>();
        queue.offer(new int[] {0, 0});
        dist[0][0] = 0;
        int[][] dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        while (!queue.isEmpty()) {
            int[] cur = queue.poll();
            for (int[] d : dirs) {
                int r = cur[0] + d[0], c = cur[1] + d[1];
                if (r >= 0 && c >= 0 && r < n && c < n && grid[r][c] == 0 && dist[r][c] == -1) {
                    dist[r][c] = dist[cur[0]][cur[1]] + 1;
                    queue.offer(new int[] {r, c});
                }
            }
        }
        System.out.println("shortest path steps = " + dist[n - 1][n - 1]);

        // palindrome check from both ends
        Deque<Character> chars = new ArrayDeque<>();
        for (char c : "racecar".toCharArray()) chars.addLast(c);
        boolean pal = true;
        while (chars.size() > 1) if (chars.pollFirst() != chars.pollLast()) pal = false;
        System.out.println("racecar palindrome? " + pal);
    }
}
```

Output:

```text
window max [3, 3, 5, 5, 6, 7]
shortest path steps = 4
racecar palindrome? true
```

## 7. Interview points
- `Deque<Integer> stack = new ArrayDeque<>();` is the modern stack; `Queue<Integer> q = new ArrayDeque<>();` is the modern queue.
- No nulls: `offer(null)` throws `NullPointerException`.
- `push`/`pop`/`peek` work on the **front**; `offer`/`poll`/`peek` (as a Queue) add at the back and take from the front, so `peek` means "front" in both cases.
- ArrayDeque vs LinkedList: ArrayDeque is faster and uses less memory; LinkedList allows null and index access.
