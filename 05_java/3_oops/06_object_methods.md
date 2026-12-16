# 06 – toString, equals and hashCode

Every class gets these methods from `Object`. Override them to make your objects useful.

| Method | Default behaviour | Override it to |
|---|---|---|
| `toString()` | Something like `Student@1b6d3586` | Print readable data |
| `equals()` | Same as `==` (same address) | Compare the content |
| `hashCode()` | Usually different for each object | Work correctly in HashMap and HashSet |

## The contract
1. If `a.equals(b)` is true, then `a.hashCode() == b.hashCode()` **must** be true.
2. The same hashCode does **not** mean the objects are equal (a collision).

**So if you override `equals`, always override `hashCode` too.** Otherwise HashSet looks in the wrong bucket and keeps duplicates.

```java
import java.util.HashSet;
import java.util.Objects;

class Bad {
    int id;
    Bad(int id) { this.id = id; }
    @Override
    public boolean equals(Object o) { return o instanceof Bad && ((Bad) o).id == id; }
    // hashCode is missing
}

class Good {
    int id;
    String name;

    Good(int id, String name) {
        this.id = id;
        this.name = name;
    }

    @Override
    public boolean equals(Object o) {
        if (this == o) return true;                                  // same object
        if (o == null || getClass() != o.getClass()) return false;   // null or another type
        Good other = (Good) o;
        return id == other.id && Objects.equals(name, other.name);
    }

    @Override
    public int hashCode() { return Objects.hash(id, name); }

    @Override
    public String toString() { return name + "#" + id; }
}

public class EqualsDemo {
    public static void main(String[] args) {
        System.out.println(new Bad(1).equals(new Bad(1)));
        HashSet<Good> set = new HashSet<>();
        set.add(new Good(1, "Arun"));
        set.add(new Good(1, "Arun"));        // refused: equal to the first
        System.out.println(set.size() + " " + set);
    }
}
```

Output:

```text
true
1 [Arun#1]
```

With `Bad` objects, the set would almost always keep both copies, even though `equals` says they are the same.

## Shallow copy vs deep copy

| Shallow | Deep |
|---|---|
| Copies the addresses; inner objects are shared | Copies the inner objects too |
| A change inside one shows in the other | Fully independent |

```java
import java.util.Arrays;

public class CopyDemo {
    public static void main(String[] args) {
        int[][] a = {{1, 2}, {3, 4}};
        int[][] shallow = a.clone();              // the rows are shared
        int[][] deep = new int[a.length][];
        for (int i = 0; i < a.length; i++) deep[i] = a[i].clone();
        a[0][0] = 99;
        System.out.println(Arrays.deepToString(shallow));
        System.out.println(Arrays.deepToString(deep));
    }
}
```

Output:

```text
[[99, 2], [3, 4]]
[[1, 2], [3, 4]]
```

## Solved problem: sort students with Comparable

```java
import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;

class Student implements Comparable<Student> {
    String name;
    int marks;

    Student(String name, int marks) {
        this.name = name;
        this.marks = marks;
    }

    @Override
    public int compareTo(Student o) {
        return Integer.compare(o.marks, marks);      // natural order: highest marks first
    }

    @Override
    public String toString() { return name + ":" + marks; }
}

public class SortStudents {
    public static void main(String[] args) {
        ArrayList<Student> list = new ArrayList<>();
        list.add(new Student("Priya", 85));
        list.add(new Student("Arun", 70));
        list.add(new Student("Divya", 92));
        Collections.sort(list);                              // uses compareTo
        System.out.println(list);
        list.sort(Comparator.comparing(s -> s.name));        // another order: by name
        System.out.println(list);
    }
}
```

Output:

```text
[Divya:92, Priya:85, Arun:70]
[Arun:70, Divya:92, Priya:85]
```

## Try yourself
Create a `Point(x, y)` class that works correctly as a HashMap key.
