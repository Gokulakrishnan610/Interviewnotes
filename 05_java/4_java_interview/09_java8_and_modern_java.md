# 09 – Java 8 and Modern Java

## 1. What Java 8 added (the list to say aloud)
Lambdas, functional interfaces, method references, **Streams**, `Optional`, `default` and `static` methods in interfaces, the new date-time API (`java.time`), `CompletableFuture`, `ConcurrentHashMap` improvements, Nashorn (removed later).

## 2. Lambdas and functional interfaces
A **functional interface** has exactly **one abstract method**; a lambda is a short way to write an object of it. `@FunctionalInterface` makes the compiler check it.

| Interface | Method | Example |
|---|---|---|
| `Predicate<T>` | `boolean test(T)` | `n -> n % 2 == 0` |
| `Function<T,R>` | `R apply(T)` | `s -> s.length()` |
| `Consumer<T>` | `void accept(T)` | `s -> System.out.println(s)` |
| `Supplier<T>` | `T get()` | `() -> new ArrayList<>()` |
| `BiFunction<T,U,R>` | `R apply(T,U)` | `(a, b) -> a + b` |
| `UnaryOperator<T>` / `BinaryOperator<T>` | same type in and out | `x -> x * 2`, `Integer::sum` |

**Method references:** `String::toUpperCase`, `System.out::println`, `Student::new`, `Math::max`.

**Effectively final:** a lambda can use a local variable only if it's never reassigned (it captures the **value**).

## 3. Streams
A stream is a **pipeline** over data: source → intermediate operations (lazy) → one terminal operation (runs everything).

```mermaid
flowchart LR
    S[Source<br/>list.stream] --> F["filter<br/>(lazy)"] --> M["map<br/>(lazy)"] --> SO["sorted<br/>(lazy)"] --> T["collect / forEach / count<br/>(terminal: runs it all)"]
```

```java
import java.util.*;
import java.util.stream.*;

record Employee(String name, String dept, double salary, int age) {}

public class StreamDemo {
    public static void main(String[] args) {
        List<Employee> emps = List.of(
            new Employee("Arun", "IT", 60000, 28),
            new Employee("Bala", "HR", 40000, 35),
            new Employee("Chitra", "IT", 85000, 31),
            new Employee("Divya", "Sales", 50000, 26),
            new Employee("Ezhil", "IT", 72000, 40));

        // 1. Names of IT employees earning > 65000, sorted
        System.out.println(emps.stream()
            .filter(e -> e.dept().equals("IT") && e.salary() > 65000)
            .map(Employee::name).sorted().toList());

        // 2. Group by department -> count
        Map<String, Long> byDept = emps.stream()
            .collect(Collectors.groupingBy(Employee::dept, TreeMap::new, Collectors.counting()));
        System.out.println(byDept);

        // 3. Average salary per department
        Map<String, Double> avg = emps.stream()
            .collect(Collectors.groupingBy(Employee::dept, TreeMap::new, Collectors.averagingDouble(Employee::salary)));
        System.out.println(avg);

        // 4. Highest paid employee
        System.out.println(emps.stream().max(Comparator.comparingDouble(Employee::salary)).map(Employee::name).orElse("none"));

        // 5. Second highest salary (classic question)
        System.out.println(emps.stream().map(Employee::salary).distinct()
            .sorted(Comparator.reverseOrder()).skip(1).findFirst().orElse(0.0));

        // 6. Partition: age above 30 or not
        System.out.println(emps.stream().collect(Collectors.partitioningBy(e -> e.age() > 30,
            Collectors.mapping(Employee::name, Collectors.toList()))));

        // 7. Total salary with reduce
        System.out.println(emps.stream().map(Employee::salary).reduce(0.0, Double::sum));

        // 8. Character frequency of a word (very common)
        String word = "programming";
        Map<Character, Long> freq = word.chars().mapToObj(c -> (char) c)
            .collect(Collectors.groupingBy(c -> c, LinkedHashMap::new, Collectors.counting()));
        System.out.println(freq);

        // 9. First non-repeated character (LinkedHashMap keeps the order of first appearance)
        System.out.println(freq.entrySet().stream()
            .filter(en -> en.getValue() == 1).map(Map.Entry::getKey).findFirst().orElse(null));

        // 10. flatMap: all unique skills
        List<List<String>> skills = List.of(List.of("Java", "SQL"), List.of("Python", "Java"));
        System.out.println(skills.stream().flatMap(List::stream).distinct().toList());
    }
}
```

Output:

```text
[Chitra, Ezhil]
{HR=1, IT=3, Sales=1}
{HR=40000.0, IT=72333.33333333333, Sales=50000.0}
Chitra
72000.0
{false=[Arun, Divya], true=[Bala, Chitra, Ezhil]}
307000.0
{p=1, r=2, o=1, g=2, a=1, m=2, i=1, n=1}
p
[Java, SQL, Python]
```

### Stream facts interviewers check
- **Lazy:** nothing runs until a terminal operation. `filter` + `findFirst` stops at the first match.
- **Single use:** a stream can't be reused; calling a second terminal operation throws `IllegalStateException`.
- **`map` vs `flatMap`:** one-to-one vs one-to-many (flattens nested lists).
- **Intermediate:** `filter, map, flatMap, distinct, sorted, peek, limit, skip`. **Terminal:** `forEach, collect, reduce, count, min, max, anyMatch, allMatch, noneMatch, findFirst, findAny, toList`.
- **`Collection` vs `Stream`:** a collection **stores** data; a stream **computes** over it and doesn't store anything.
- **Parallel streams:** `parallelStream()` splits work on the common ForkJoinPool. Only for large, CPU-bound, stateless work.
- `Stream.toList()` (Java 16) returns an **unmodifiable** list; `Collectors.toList()` doesn't promise that.

## 4. Optional
A box that may or may not hold a value. Meant for **return types**, to make "no result" explicit instead of returning `null`.

```java
import java.util.Optional;

public class OptionalDemo {
    static Optional<String> findEmail(String user) {
        return user.equals("gokul") ? Optional.of("gk@example.com") : Optional.empty();
    }

    public static void main(String[] args) {
        System.out.println(findEmail("gokul").map(String::toUpperCase).orElse("no email"));
        System.out.println(findEmail("ravi").map(String::toUpperCase).orElse("no email"));
        findEmail("gokul").ifPresent(e -> System.out.println("send to " + e));
        System.out.println(Optional.ofNullable(null).isPresent());
    }
}
```

Output:

```text
GK@EXAMPLE.COM
no email
send to gk@example.com
false
```

- `orElse(x)` **always** evaluates `x`; `orElseGet(() -> x)` only when empty (matters if `x` is expensive).
- Don't use `Optional` for fields or method parameters, and never call `get()` without checking.

## 5. New date-time API (`java.time`)
`LocalDate`, `LocalTime`, `LocalDateTime`, `ZonedDateTime`, `Instant`, `Duration`, `Period`, `DateTimeFormatter`. **Immutable and thread-safe**, unlike the old `Date` and `SimpleDateFormat`.

```java
LocalDate joined = LocalDate.of(2025, 4, 1);
long months = ChronoUnit.MONTHS.between(joined, LocalDate.of(2025, 11, 30));   // 7
```

## 6. Java 9 → 21 features (shows you're up to date)

| Version | Feature | Example |
|---|---|---|
| 9 | `List.of`, `Set.of`, `Map.of` (immutable), private interface methods, modules (JPMS), JShell | `List.of(1, 2)` |
| 10 | `var` for local variables | `var map = new HashMap<String, Integer>();` |
| 11 (LTS) | `String.isBlank`, `strip`, `lines`, `repeat`; `HttpClient`; run `java File.java` directly | `" ".isBlank()` |
| 14 | Switch expressions; helpful NullPointerException messages | below |
| 15 | Text blocks `"""` | multi-line SQL/JSON |
| 16 | **Records**; pattern matching for `instanceof` | `record Point(int x, int y) {}` |
| 17 (LTS) | **Sealed classes** | `sealed interface Shape permits Circle, Square` |
| 21 (LTS) | **Virtual threads**; pattern matching for `switch`; record patterns; sequenced collections (`getFirst()`, `getLast()`) | below |

```java
sealed interface Shape permits Circle, Square {}
record Circle(double r) implements Shape {}
record Square(double side) implements Shape {}

public class ModernJava {
    static double area(Shape s) {
        return switch (s) {                                   // pattern matching switch (Java 21)
            case Circle c -> Math.round(Math.PI * c.r() * c.r());
            case Square sq -> sq.side() * sq.side();
        };                                                    // no default needed: sealed
    }

    public static void main(String[] args) {
        System.out.println(area(new Circle(2)));
        System.out.println(area(new Square(3)));

        String day = "SAT";
        String type = switch (day) {                          // switch expression (Java 14)
            case "SAT", "SUN" -> "weekend";
            default -> "weekday";
        };
        System.out.println(type);

        Object o = "hello";
        if (o instanceof String s && s.length() > 3) System.out.println(s.toUpperCase());

        String json = """
            {"name": "Gokul"}""";                             // text block (Java 15)
        System.out.println(json);
        System.out.println(new Circle(1.5));                  // records get toString for free
    }
}
```

Output:

```text
13.0
9.0
weekend
HELLO
{"name": "Gokul"}
Circle[r=1.5]
```

**Records** give a constructor, getters (`r()`), `equals`, `hashCode` and `toString`. Fields are `final`; a record can't extend another class.

## 7. Interview questions
1. **Why were default methods added?** To add new methods to old interfaces (`Collection.stream()`) without breaking every class that implements them.
2. **Lambda vs anonymous class?** A lambda only works for functional interfaces, has no own `this` (it uses the enclosing one), and doesn't create a separate `.class` file (uses `invokedynamic`).
3. **`Predicate.and/or/negate`?** Combine conditions: `isAdult.and(isIndian)`.
4. **`Comparator.comparing(...).thenComparing(...)`?** Sort by one key, then another; `.reversed()` for descending.
5. **Find duplicates in a list with streams?** `list.stream().filter(x -> !seen.add(x)).collect(toSet())` with a `Set seen`, or `groupingBy(identity, counting())` and keep counts > 1.
6. **`peek` use?** Debugging a pipeline; don't put real logic in it.
7. **`findFirst` vs `findAny`?** Same on sequential streams; `findAny` can be faster on parallel streams.
8. **Why is `java.time` better than `Date`?** Immutable, thread-safe, clear types (date vs time vs zone), months start at 1.
9. **What is `var`'s limit?** Only local variables with an initialiser; not for fields, parameters or `null` initialisation.
10. **What is an LTS release?** Long-Term Support: 8, 11, 17, 21, 25. Companies usually run an LTS.
