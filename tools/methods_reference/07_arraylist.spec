@file 07_arraylist.md
# 07 – ArrayList: Every Method

`ArrayList<E>` is a **resizable array**. It is the default `List` you should reach for.

- Inside: an `Object[] elementData` plus a `size`. `new ArrayList<>()` starts with an empty array; the first `add` makes room for **10**. When full it grows by **50%** (`newCapacity = old + old/2`) and copies everything (`Arrays.copyOf`).
- `get(i)` / `set(i)` are O(1). `add(e)` at the end is O(1) amortised. `add(i, e)` / `remove(i)` in the middle are O(n) because elements shift.
- Allows duplicates and `null`. Keeps insertion order. **Not synchronized.**
- `class ArrayList<E> extends AbstractList<E> implements List<E>, RandomAccess, Cloneable, Serializable`.

```mermaid
flowchart LR
    subgraph before[size 4, capacity 4: full]
        a0[10] --- a1[20] --- a2[30] --- a3[40]
    end
    before -- "add(50): copy to new array of capacity 6" --> after
    subgraph after[size 5, capacity 6]
        b0[10] --- b1[20] --- b2[30] --- b3[40] --- b4[50] --- b5[ ]
    end
```

## 1. Creating

@table
@setup List<Integer> src = List.of(3, 1, 2);
new ArrayList<>() ;; Empty list (capacity 10 after the first add) ;; new ArrayList<String>()
new ArrayList<>(int initialCapacity) ;; Empty, but with room for n elements (avoids re-growing) ;; new ArrayList<String>(1000).size()
+ new ArrayList<>(-1) ;; Negative capacity ;; new ArrayList<String>(-1)
new ArrayList<>(Collection c) ;; Copy of another collection ;; new ArrayList<>(src)
+ from an array ;; Modifiable list from an array ;; new ArrayList<>(Arrays.asList("x", "y"))
+ List.of(...) is NOT an ArrayList ;; List.of gives an unmodifiable list ;; List.of(1, 2).add(3)
+ Stream → ArrayList ;; collect into a modifiable list ;; Stream.of(5, 6).collect(Collectors.toCollection(ArrayList::new))
@end

## 2. Adding

@table
@setup List<String> list = new ArrayList<>(List.of("a", "b", "c"));
boolean add(E e) ;; Add at the end (always returns true) ;; list.add("d"); ;; list
void add(int index, E e) ;; Insert at index, shifting the rest right ;; list.add(1, "X"); ;; list
+ add(size(), e) ;; index == size() is allowed (adds at the end) ;; list.add(3, "end"); ;; list
+ add(bad index, e) ;; index > size() throws ;; list.add(5, "?"); ;; list
boolean addAll(Collection c) ;; Add all at the end ;; list.addAll(List.of("x", "y")); ;; list
boolean addAll(int index, Collection c) ;; Insert all at index ;; list.addAll(0, List.of("p", "q")); ;; list
void addFirst(E e) ;; Insert at the front (Java 21) ;; list.addFirst("first"); ;; list
void addLast(E e) ;; Add at the end (Java 21) ;; list.addLast("last"); ;; list
+ add(null) ;; null is allowed ;; list.add(null); ;; list
@end

## 3. Reading

@table
@setup List<String> list = new ArrayList<>(List.of("a", "b", "c", "b"));
E get(int index) ;; Element at index, O(1) ;; list.get(2)
+ get(bad index) ;; Out of range throws ;; list.get(4)
E getFirst() ;; First element (Java 21) ;; list.getFirst()
E getLast() ;; Last element (Java 21) ;; list.getLast()
+ get(size() - 1) ;; Last element, the pre-Java-21 way ;; list.get(list.size() - 1)
int size() ;; Number of elements ;; list.size()
boolean isEmpty() ;; size() == 0 ;; list.isEmpty()
@end

## 4. Searching

@table
@setup List<String> list = new ArrayList<>(List.of("a", "b", "c", "b"));
boolean contains(Object o) ;; Linear search using equals, O(n) ;; list.contains("c")
boolean containsAll(Collection c) ;; All present? ;; list.containsAll(List.of("a", "z"))
int indexOf(Object o) ;; First index, -1 if absent ;; list.indexOf("b")
int lastIndexOf(Object o) ;; Last index ;; list.lastIndexOf("b")
+ indexOf (absent) ;; Not found ;; list.indexOf("z")
Collections.binarySearch(list, key) ;; O(log n) search in a SORTED list ;; Collections.binarySearch(List.of(1, 3, 5, 7), 5)
@end

## 5. Changing

@table
@setup List<String> list = new ArrayList<>(List.of("a", "b", "c", "d"));
E set(int index, E e) ;; Replace; returns the OLD element ;; list.set(1, "B")
+ set (effect) ;; The list after set ;; list.set(1, "B"); ;; list
void replaceAll(UnaryOperator op) ;; Change every element (Java 8) ;; list.replaceAll(String::toUpperCase); ;; list
void sort(Comparator c) ;; Sort in place; null means natural order ;; List<Integer> n = new ArrayList<>(List.of(3, 1, 2)); n.sort(null); ;; n
+ sort(Comparator.reverseOrder()) ;; Descending ;; List<Integer> n = new ArrayList<>(List.of(3, 1, 2)); n.sort(Comparator.reverseOrder()); ;; n
Collections.reverse(list) ;; Reverse in place ;; Collections.reverse(list); ;; list
Collections.swap(list, i, j) ;; Swap two positions ;; Collections.swap(list, 0, 3); ;; list
@end

## 6. Removing

@table
@setup List<String> list = new ArrayList<>(List.of("a", "b", "c", "b"));
@setup List<Integer> nums = new ArrayList<>(List.of(10, 20, 30, 10));
E remove(int index) ;; Remove at index; returns the removed element ;; list.remove(0)
boolean remove(Object o) ;; Remove the FIRST match; true if found ;; list.remove("b"); ;; list
+ remove(int) vs remove(Object) on Integer list ;; remove(1) removes INDEX 1 ;; nums.remove(1); ;; nums
+ remove(Integer.valueOf(x)) ;; Box it to remove the VALUE ;; nums.remove(Integer.valueOf(10)); ;; nums
E removeFirst() ;; Remove the first (Java 21) ;; list.removeFirst()
E removeLast() ;; Remove the last (Java 21) ;; list.removeLast()
boolean removeAll(Collection c) ;; Remove EVERY occurrence of each given element ;; list.removeAll(List.of("b")); ;; list
boolean retainAll(Collection c) ;; Keep only these ;; list.retainAll(List.of("b", "c")); ;; list
boolean removeIf(Predicate p) ;; Remove all matching a condition ;; nums.removeIf(n -> n > 15); ;; nums
void clear() ;; Remove everything (capacity stays) ;; list.clear(); ;; list.size()
+ remove all duplicates ;; Keep first occurrences, in order ;; List<String> u = new ArrayList<>(new LinkedHashSet<>(list)); ;; u
@end

## 7. Views and copies

@table
@setup List<Integer> list = new ArrayList<>(List.of(1, 2, 3, 4, 5));
List<E> subList(int from, int to) ;; VIEW of from..to-1 (not a copy) ;; list.subList(1, 4)
+ subList().clear() ;; Changing the view changes the original: removes a range ;; list.subList(1, 4).clear(); ;; list
+ copy of a range ;; Wrap in a new ArrayList to get an independent copy ;; List<Integer> part = new ArrayList<>(list.subList(0, 2)); part.add(99); ;; list
List<E> reversed() ;; Reverse-order view (Java 21) ;; list.reversed()
Object clone() ;; Shallow copy (needs a cast) ;; ArrayList<Integer> al = new ArrayList<>(list); ArrayList<Integer> cp = (ArrayList<Integer>) al.clone(); cp.add(6); ;; al
static List.copyOf(Collection c) ;; Unmodifiable copy (Java 10) ;; List.copyOf(list).getClass().getSimpleName().startsWith("List")
@end

## 8. Converting and iterating

@table
@setup List<String> list = new ArrayList<>(List.of("x", "y", "z"));
Object[] toArray() ;; To Object[] ;; list.toArray()
T[] toArray(T[] a) ;; To String[] ;; list.toArray(new String[0])
+ toArray(IntFunction) ;; Same, Java 11 style ;; list.toArray(String[]::new)
+ List<Integer> → int[] ;; Needs a stream ;; List.of(1, 2, 3).stream().mapToInt(Integer::intValue).toArray()
String toString() ;; [x, y, z] format ;; list.toString()
+ String.join ;; Without brackets ;; String.join("", list)
Iterator iterator() ;; See page 06 ;; list.iterator().next()
ListIterator listIterator() ;; Two-way iterator ;; list.listIterator(3).previous()
void forEach(Consumer c) ;; Run code for each ;; StringBuilder sb = new StringBuilder(); list.forEach(s -> sb.append(s).append(';')); ;; sb
Stream stream() / parallelStream() ;; Streams ;; list.stream().filter(s -> !s.equals("y")).toList()
Spliterator spliterator() ;; For streams ;; list.spliterator().estimateSize()
for (int i = 0; ...) / for (E e : list) ;; Index loop / for-each loop ;; int total = 0; for (String s : list) total += s.length(); ;; total
boolean equals(Object o) ;; Same elements, same order (any List type) ;; list.equals(new LinkedList<>(List.of("x", "y", "z")))
int hashCode() ;; Based on the elements ;; list.hashCode() == List.of("x", "y", "z").hashCode()
@end

## 9. Capacity

@table
@setup ArrayList<Integer> al = new ArrayList<>();
void ensureCapacity(int min) ;; Grow once now (before adding many) ;; al.ensureCapacity(10_000); ;; al.size()
void trimToSize() ;; Shrink the inner array to size (save memory) ;; al.add(1); al.trimToSize(); ;; al
@end

## 10. Practice program

```java
import java.util.*;

public class ArrayListPractice {
    record Student(String name, int marks) {}

    public static void main(String[] args) {
        List<Student> students = new ArrayList<>();
        students.add(new Student("Anu", 82));
        students.add(new Student("Bala", 95));
        students.add(new Student("Chitra", 67));
        students.add(new Student("Dev", 95));

        students.sort(Comparator.comparingInt(Student::marks).reversed().thenComparing(Student::name));
        for (int i = 0; i < students.size(); i++) {
            System.out.println((i + 1) + ". " + students.get(i).name() + " " + students.get(i).marks());
        }

        students.removeIf(s -> s.marks() < 70);
        System.out.println("passed: " + students.size());

        List<String> names = new ArrayList<>();
        for (Student s : students) names.add(s.name());
        System.out.println(names + " contains Bala? " + names.contains("Bala"));

        // merge two sorted lists
        List<Integer> a = List.of(1, 4, 9), b = List.of(2, 3, 10, 12);
        List<Integer> merged = new ArrayList<>();
        int i = 0, j = 0;
        while (i < a.size() && j < b.size()) merged.add(a.get(i) <= b.get(j) ? a.get(i++) : b.get(j++));
        while (i < a.size()) merged.add(a.get(i++));
        while (j < b.size()) merged.add(b.get(j++));
        System.out.println("merged " + merged);

        // 2D list (list of lists), e.g. Pascal's triangle
        List<List<Integer>> rows = new ArrayList<>();
        for (int r = 0; r < 5; r++) {
            List<Integer> row = new ArrayList<>();
            for (int c = 0; c <= r; c++) row.add(c == 0 || c == r ? 1 : rows.get(r - 1).get(c - 1) + rows.get(r - 1).get(c));
            rows.add(row);
        }
        System.out.println(rows);
    }
}
```

Output:

```text
1. Bala 95
2. Dev 95
3. Anu 82
4. Chitra 67
passed: 3
[Bala, Dev, Anu] contains Bala? true
merged [1, 2, 3, 4, 9, 10, 12]
[[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
```

## 11. Interview points
- **Array vs ArrayList:** fixed vs growable; primitives vs objects only; `length` vs `size()`.
- **ArrayList vs LinkedList:** ArrayList wins for `get(i)` and is usually faster overall because of CPU cache locality; LinkedList only wins for many adds/removes at the ends or through an iterator.
- **ArrayList vs Vector:** Vector is synchronized (slower) and grows by 100%; it is legacy.
- Default capacity **10**, growth **1.5×**.
- `remove(int)` vs `remove(Object)` on a `List<Integer>`: `list.remove(1)` removes index 1.
- `Arrays.asList` gives a fixed-size list; `List.of` gives an unmodifiable list; `new ArrayList<>(...)` gives a normal one.
- `subList` is a view: changes go through to the original, and changing the original's size makes the view throw `ConcurrentModificationException`.
- Thread-safe options: `Collections.synchronizedList(new ArrayList<>())` or `CopyOnWriteArrayList`.
