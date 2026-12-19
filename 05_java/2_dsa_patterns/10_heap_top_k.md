# 10 – Heap and Top K

A **heap** (`PriorityQueue` in Java) always gives the smallest or largest element first. `offer` and `poll` take O(log n), `peek` takes O(1).

| Question | Use |
|---|---|
| k **largest** | **Min**-heap of size k (throw away the smallest) |
| k **smallest** | **Max**-heap of size k |

It feels reversed, but the heap holds the k winners, and its top is the weakest winner, the first one to be replaced.

## Problem 1: kth largest element
Sorting takes O(n log n). A heap of size k takes O(n log k).

```
k = 2, a = [3 2 1 5 6 4]
3 → [3]   2 → [2 3]   1 → add, remove 1 → [2 3]
5 → remove 2 → [3 5]  6 → remove 3 → [5 6]  4 → remove 4 → [5 6]
top = 5 = 2nd largest
```

<!-- how-it-works -->
**How it works, step by step**

`a = {3, 2, 1, 5, 6, 4}`, k = 2:

Green = inside the heap, faded = thrown away. The top of the heap (smallest green) is the answer.

```steps
3 2 1 5 6 4 :: i=0 :: Add 3. Heap [3], top 3 :: g=0
3 2 1 5 6 4 :: i=1 :: Add 2. Heap [2, 3], top 2 :: g=0,1
3 2 1 5 6 4 :: i=2 :: Add 1. 3 inside, remove the smallest: 1. Heap [2, 3], top 2 :: g=0,1 dim=2
3 2 1 5 6 4 :: i=3 :: Add 5. 3 inside, remove the smallest: 2. Heap [3, 5], top 3 :: g=0,3 dim=1,2
3 2 1 5 6 4 :: i=4 :: Add 6. 3 inside, remove the smallest: 3. Heap [5, 6], top 5 :: g=3,4 dim=0,1,2
3 2 1 5 6 4 :: i=5 :: Add 4. 3 inside, remove the smallest: 4. Heap [5, 6], top 5 :: g=3,4 dim=0,1,2,5
```


```java
import java.util.PriorityQueue;

public class KthLargest {
    public static void main(String[] args) {
        int[] a = {3, 2, 1, 5, 6, 4};
        int k = 2;
        PriorityQueue<Integer> heap = new PriorityQueue<>();
        for (int x : a) {
            heap.offer(x);
            if (heap.size() > k) heap.poll();     // remove the smallest
        }
        System.out.println(heap.peek());
    }
}
```

Output:

```text
5
```

## Problem 2: top k frequent elements
Count with a HashMap, then keep k in a heap ordered by count.

<!-- how-it-works -->
**How it works, step by step**

| Add | Heap (lowest count on top) | Action |
|---|---|---|
| 1 (count 3) | 1 | size ≤ 2: keep |
| 2 (count 2) | 2, 1 | size ≤ 2: keep |
| 3 (count 1) | 3, 2, 1 | size 3 > 2: remove the top, 3 |
| (end) | 2, 1 | poll prints 2 then 1 (least frequent first) |

Counts first: 1 → 3 times, 2 → 2 times, 3 → 1 time.


```java
import java.util.HashMap;
import java.util.PriorityQueue;

public class TopKFrequent {
    public static void main(String[] args) {
        int[] a = {1, 1, 1, 2, 2, 3};
        int k = 2;
        HashMap<Integer, Integer> count = new HashMap<>();
        for (int x : a) count.put(x, count.getOrDefault(x, 0) + 1);

        PriorityQueue<Integer> heap = new PriorityQueue<>((x, y) -> count.get(x) - count.get(y));
        for (int x : count.keySet()) {
            heap.offer(x);
            if (heap.size() > k) heap.poll();
        }
        while (!heap.isEmpty()) System.out.print(heap.poll() + " ");   // least frequent first
        System.out.println();
    }
}
```

Output:

```text
2 1
```

## Problem 3: merge k sorted arrays
Keep the front element of each array in a heap. Take the smallest, then add the next one from the same array.

<!-- how-it-works -->
**How it works, step by step**

Arrays `{1, 4, 7}`, `{2, 5}`, `{3, 6, 8}`. The heap always holds the front value of each array:

| Take smallest | Then | Heap values | Output so far |
|---|---|---|---|
| 1 (array 0) | push 4 (array 0) | `[2, 3, 4]` | 1 |
| 2 (array 1) | push 5 (array 1) | `[3, 4, 5]` | 1 2 |
| 3 (array 2) | push 6 (array 2) | `[4, 5, 6]` | 1 2 3 |
| 4 (array 0) | push 7 (array 0) | `[5, 6, 7]` | 1 2 3 4 |
| 5 (array 1) | array 1 finished | `[6, 7]` | 1 2 3 4 5 |
| 6 (array 2) | push 8 (array 2) | `[7, 8]` | 1 2 3 4 5 6 |
| 7 (array 0) | array 0 finished | `[8]` | 1 2 3 4 5 6 7 |
| 8 (array 2) | array 2 finished | `[]` | 1 2 3 4 5 6 7 8 |


```java
import java.util.PriorityQueue;

public class MergeK {
    public static void main(String[] args) {
        int[][] a = {{1, 4, 7}, {2, 5}, {3, 6, 8}};
        // each entry: {value, which array, index in that array}
        PriorityQueue<int[]> heap = new PriorityQueue<>((x, y) -> Integer.compare(x[0], y[0]));
        for (int i = 0; i < a.length; i++) heap.offer(new int[]{a[i][0], i, 0});
        while (!heap.isEmpty()) {
            int[] t = heap.poll();
            System.out.print(t[0] + " ");
            int row = t[1], next = t[2] + 1;
            if (next < a[row].length) heap.offer(new int[]{a[row][next], row, next});
        }
        System.out.println();
    }
}
```

Output:

```text
1 2 3 4 5 6 7 8
```

## Try yourself
1. Find the k points closest to (0, 0).
2. Join ropes `{4, 3, 2, 6}` at the lowest cost, where joining costs the sum of the two lengths. *(Always join the two smallest. Answer: 29)*

<!-- practice-link -->
**Next:** [Heap and Top K: practice questions](10_heap_top_k_practice.md), 13 LeetCode problems by level (Infosys/Accenture, Zoho, Google/Amazon).
