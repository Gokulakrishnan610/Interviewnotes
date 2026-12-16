# 09 – Vector and Stack: Every Method

Both are **legacy** classes from Java 1.0. You will rarely write them in new code, but interviewers ask about them.

- `Vector<E>` is like ArrayList but **every method is synchronized** (thread-safe, slower). Default capacity 10; it **doubles** when full (or grows by `capacityIncrement` if you give one).
- `Stack<E> extends Vector<E>` and adds `push`, `pop`, `peek`, `empty`, `search`. Because it extends Vector it also lets you `get(i)` or `add(i, e)` in the middle, which breaks the idea of a stack.
- Modern replacement: `ArrayDeque` for stacks, `ArrayList` (or `CopyOnWriteArrayList` / `Collections.synchronizedList`) for lists.

## 1. Vector: constructors and capacity

Each row below starts from this setup:

```java
Vector<Integer> v = new Vector<>(List.of(1, 2, 3));
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `new Vector<>()` | Capacity 10 | `new Vector<Integer>().capacity()` | `10` |
| `new Vector<>(int capacity)` | Your capacity | `new Vector<Integer>(4).capacity()` | `4` |
| `new Vector<>(int capacity, int increment)` | Grow by a fixed amount instead of doubling | `Vector<Integer> g = new Vector<>(2, 3); g.add(1); g.add(2); g.add(3);` | `g.capacity() = 5` |
| `new Vector<>(Collection c)` | Copy | `new Vector<>(List.of(7, 8))` | `[7, 8]` |
| `int capacity()` | Current room | `v.capacity()` | `3` |
| `doubling` | Full vector of capacity 2 grows to 4 | `Vector<Integer> g = new Vector<>(2); g.add(1); g.add(2); g.add(3);` | `g.capacity() = 4` |
| `void ensureCapacity(int min)` | Grow now | `v.ensureCapacity(50);` | `v.capacity() = 50` |
| `void trimToSize()` | Shrink to size | `v.trimToSize();` | `v.capacity() = 3` |
| `void setSize(int n)` | Cut, or pad with null | `v.setSize(5);` | `v = [1, 2, 3, null, null]` |

## 2. Vector: old-style methods (from before the Collections Framework)

Each has a modern `List` equivalent, shown in the description.

Each row below starts from this setup:

```java
Vector<String> v = new Vector<>(List.of("a", "b", "c"));
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `void addElement(E e)` | = add(e) | `v.addElement("d");` | `v = [a, b, c, d]` |
| `void insertElementAt(E e, int index)` | = add(index, e) (note the reversed argument order) | `v.insertElementAt("X", 1);` | `v = [a, X, b, c]` |
| `E elementAt(int index)` | = get(index) | `v.elementAt(2)` | `"c"` |
| `E firstElement()` | = getFirst() | `v.firstElement()` | `"a"` |
| `E lastElement()` | = getLast() | `v.lastElement()` | `"c"` |
| `void setElementAt(E e, int index)` | = set(index, e) | `v.setElementAt("B", 1);` | `v = [a, B, c]` |
| `boolean removeElement(Object o)` | = remove(o) | `v.removeElement("a");` | `v = [b, c]` |
| `void removeElementAt(int index)` | = remove(index) | `v.removeElementAt(0);` | `v = [b, c]` |
| `void removeAllElements()` | = clear() | `v.removeAllElements();` | `v.size() = 0` |
| `Enumeration elements()` | Old iterator: hasMoreElements() / nextElement() | `Enumeration<String> en = v.elements(); StringBuilder sb = new StringBuilder(); while (en.hasMoreElements()) sb.append(en.nextElement());` | `sb = "abc"` |
| `void copyInto(Object[] arr)` | Copy into an existing array | `String[] arr = new String[3]; v.copyInto(arr);` | `arr = [a, b, c]` |
| `int indexOf(Object o, int from) / lastIndexOf(Object o, int from)` | Search from a position (extra overloads) | `new Vector<>(List.of(1, 2, 1, 2)).indexOf(1, 1)` | `2` |

Each row below starts from this setup:

```java
Vector<Integer> v = new Vector<>(List.of(1, 2, 3, 4));
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `addAll / removeAll / retainAll / containsAll` | Bulk operations (synchronized) | `v.removeAll(List.of(2, 4));` | `v.containsAll(List.of(1, 3)) + " " + v = "true [1, 3]"` |
| `equals / hashCode` | Same rules as every List | `v.equals(List.of(1, 2, 3, 4)) + " " + (v.hashCode() == List.of(1, 2, 3, 4).hashCode())` | `"true true"` |
| `stream / parallelStream / spliterator` | Streams | `v.parallelStream().mapToInt(Integer::intValue).sum() + " " + v.spliterator().estimateSize()` | `"10 4"` |

Vector also has every `List` method: `add`, `get`, `set`, `remove`, `contains`, `indexOf`, `subList`, `sort`, `replaceAll`, `removeIf`, `getFirst/getLast/addFirst/addLast/removeFirst/removeLast/reversed`, `iterator`, `listIterator`, `stream`, `forEach`, `clone`, `toArray`, ... all behave as on [ArrayList](07_arraylist.md), just synchronized.

## 3. Stack

Each row below starts from this setup:

```java
Stack<Integer> st = new Stack<>();
```

| Method | What it does | Example | Result |
|---|---|---|---|
| `E push(E item)` | Put on top; returns the item | `st.push(1); st.push(2); st.push(3);` | `st = [1, 2, 3]` |
| `printing order` | toString shows bottom → top (it is a Vector) | `st.push(1); st.push(2);` | `st.toString() = "[1, 2]"` |
| `E pop()` | Remove and return the top | `st.push(1); st.push(2);` | `st.pop() = 2` |
| `pop() on empty` | EmptyStackException (not NoSuchElementException) | `st.pop()` | `throws EmptyStackException` |
| `E peek()` | Look at the top | `st.push(5); st.push(9);` | `st.peek() = 9` |
| `peek() on empty` | Also throws | `st.peek()` | `throws EmptyStackException` |
| `boolean empty()` | Is it empty? (isEmpty() also works) | `st.empty()` | `true` |
| `int search(Object o)` | 1-based distance from the TOP, -1 if absent | `st.push(10); st.push(20); st.push(30);` | `st.search(10) + " " + st.search(30) + " " + st.search(99) = "3 1 -1"` |
| `Stack is a Vector` | Can break stack rules: get/insert in the middle | `st.push(1); st.push(2); st.add(0, 99);` | `st = [99, 1, 2]` |
| `for-each order` | Iterates bottom → top | `st.push(1); st.push(2); st.push(3); StringBuilder sb = new StringBuilder(); for (int x : st) sb.append(x);` | `sb = "123"` |
| `ArrayDeque as a stack` | Recommended replacement; iterates top → bottom | `Deque<Integer> dq = new ArrayDeque<>(); dq.push(1); dq.push(2); dq.push(3);` | `dq = [3, 2, 1]` |

## 4. Practice program: balanced brackets

```java
import java.util.*;

public class BracketCheck {
    static boolean balanced(String s) {
        Deque<Character> stack = new ArrayDeque<>();      // modern choice
        for (char c : s.toCharArray()) {
            if (c == '(' || c == '[' || c == '{') stack.push(c);
            else if (c == ')' || c == ']' || c == '}') {
                if (stack.isEmpty()) return false;
                char open = stack.pop();
                if ((c == ')' && open != '(') || (c == ']' && open != '[') || (c == '}' && open != '{')) return false;
            }
        }
        return stack.isEmpty();
    }

    public static void main(String[] args) {
        for (String s : List.of("{[()]}", "([)]", "((", "a(b)c")) {
            System.out.println(s + " -> " + balanced(s));
        }

        Stack<Integer> legacy = new Stack<>();
        for (int i = 1; i <= 3; i++) legacy.push(i * 10);
        System.out.println("Stack " + legacy + " top=" + legacy.peek() + " search(10)=" + legacy.search(10));
    }
}
```

Output:

```text
{[()]} -> true
([)] -> false
(( -> false
a(b)c -> true
Stack [10, 20, 30] top=30 search(10)=3
```

## 5. Interview points
- Vector vs ArrayList: synchronized vs not; doubles vs grows 1.5×; legacy vs modern. Both allow null and duplicates.
- Why is `Stack` discouraged? It extends `Vector` (synchronization overhead, and you can access the middle). Javadoc itself recommends `Deque<Integer> stack = new ArrayDeque<>()`.
- `Stack.pop()` on empty throws `EmptyStackException`; `ArrayDeque.pop()` throws `NoSuchElementException`.
- `Enumeration` (Vector, Hashtable) is the older, read-only version of `Iterator`.
