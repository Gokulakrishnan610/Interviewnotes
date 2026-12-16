# 10 – Generics, Serialization, Reflection and Annotations

## 1. Generics
Generics let a class or method work with **any type** while keeping **type safety at compile time**.

```java
List list = new ArrayList();          // raw type: anything goes in
list.add("a"); list.add(5);
String s = (String) list.get(1);      // ClassCastException at RUN time

List<String> names = new ArrayList<>();
names.add(5);                         // compile ERROR: caught early
```

### Generic class and generic method

```java
import java.util.List;

class Box<T> {                                        // generic class
    private final T value;
    Box(T value) { this.value = value; }
    T get() { return value; }
}

public class GenericsDemo {
    static <T extends Comparable<T>> T max(List<T> items) {   // bounded generic method
        T best = items.get(0);
        for (T item : items) if (item.compareTo(best) > 0) best = item;
        return best;
    }

    static double sum(List<? extends Number> nums) {          // read from it: extends
        double total = 0;
        for (Number n : nums) total += n.doubleValue();
        return total;
    }

    public static void main(String[] args) {
        Box<String> b = new Box<>("Java");
        System.out.println(b.get().length());
        System.out.println(max(List.of(3, 9, 4)));
        System.out.println(max(List.of("pear", "apple", "zebra")));
        System.out.println(sum(List.of(1, 2.5, 3L)));
    }
}
```

Output:

```text
4
9
zebra
6.5
```

### Wildcards: PECS (Producer Extends, Consumer Super)

| Wildcard | Means | You can | Example |
|---|---|---|---|
| `<?>` | Any type | Read as `Object` | `printAll(List<?> list)` |
| `<? extends Number>` | Number or a **subclass** | **Read** (it's a producer) | `sum(List<? extends Number>)` |
| `<? super Integer>` | Integer or a **superclass** | **Add** Integers (it's a consumer) | `addNumbers(List<? super Integer>)` |

`List<Integer>` is **not** a subtype of `List<Number>` (otherwise you could add a `Double` to a list of Integers). Arrays are different: `Integer[]` **is** a `Number[]`, which is why arrays can throw `ArrayStoreException`.

### Type erasure
Generics exist only at **compile time**. The compiler checks types, then **erases** them (`List<String>` becomes `List`, `T` becomes `Object` or its bound) and inserts casts. Consequences:
- `new T()` and `new T[10]` don't compile.
- `list instanceof List<String>` doesn't compile; `List<String>.class` doesn't exist.
- You can't overload `m(List<String>)` and `m(List<Integer>)` — same erasure.
- Primitives can't be type arguments: `List<int>` ✗, `List<Integer>` ✓.

## 2. Serialization
**Serialization** turns an object into bytes (to save to a file, send over a network, cache). **Deserialization** builds the object back.

```java
import java.io.*;

class User implements Serializable {
    private static final long serialVersionUID = 1L;   // version of the class format
    String name;
    transient String password;                         // NOT saved
    static String company = "REC";                     // static: belongs to the class, NOT saved

    User(String name, String password) { this.name = name; this.password = password; }
}

public class SerializationDemo {
    public static void main(String[] args) throws Exception {
        ByteArrayOutputStream bytes = new ByteArrayOutputStream();
        try (ObjectOutputStream out = new ObjectOutputStream(bytes)) {
            out.writeObject(new User("Gokul", "secret123"));
        }
        try (ObjectInputStream in = new ObjectInputStream(new ByteArrayInputStream(bytes.toByteArray()))) {
            User u = (User) in.readObject();
            System.out.println(u.name + " / " + u.password);
        }
    }
}
```

Output:

```text
Gokul / null
```

| Question | Answer |
|---|---|
| What is `serialVersionUID`? | A version number. If the class changes and the saved bytes have a different UID, deserialization fails with `InvalidClassException`. Declare it yourself, or the JVM computes one that changes with every small edit |
| What if a field's class isn't `Serializable`? | `NotSerializableException` (mark that field `transient` or make it serializable) |
| Parent not serializable? | Its fields aren't saved; its **no-arg constructor** runs during deserialization (must exist) |
| Is a constructor called on deserialization? | Not for the serializable class itself |
| `Serializable` vs `Externalizable`? | Automatic vs you write `writeExternal`/`readExternal` yourself (more control, needs a public no-arg constructor) |
| Singleton and serialization? | Add `readResolve()` returning the instance, or use an `enum` |
| Is Java serialization used today? | Rarely for new code: it's a known **security risk** when reading untrusted data. JSON (Jackson), Protobuf or Avro are used instead |

## 3. Reflection
Reading and using classes, methods and fields **at run time**, by name. Frameworks depend on it: Spring (dependency injection), Hibernate (mapping columns to fields), JUnit (finding `@Test` methods), Jackson (JSON).

```java
import java.lang.reflect.Field;
import java.lang.reflect.Method;

class Secret {
    private String code = "1234";
    private String hello(String name) { return "hi " + name; }
}

public class ReflectionDemo {
    public static void main(String[] args) throws Exception {
        Class<?> c = Class.forName("Secret");
        Object obj = c.getDeclaredConstructor().newInstance();

        Field f = c.getDeclaredField("code");
        f.setAccessible(true);                     // break encapsulation (private!)
        System.out.println(f.get(obj));

        Method m = c.getDeclaredMethod("hello", String.class);
        m.setAccessible(true);
        System.out.println(m.invoke(obj, "Gokul"));

        for (Method each : c.getDeclaredMethods()) System.out.println("method: " + each.getName());
    }
}
```

Output:

```text
1234
hi Gokul
method: hello
```

**Downsides:** slower, skips compile-time checks, breaks encapsulation (can even break a Singleton), and modules (Java 9+) can block it.

## 4. Annotations
Metadata on code. **Retention** says how long they live: `SOURCE` (compiler only, e.g. `@Override`), `CLASS` (in the `.class` file), `RUNTIME` (readable by reflection, e.g. Spring's `@Autowired`).

```java
import java.lang.annotation.*;
import java.lang.reflect.Method;

@Retention(RetentionPolicy.RUNTIME)
@Target(ElementType.METHOD)
@interface Test {}

class CalculatorTests {
    @Test void addition() { System.out.println("addition passed"); }
    @Test void division() { System.out.println("division passed"); }
    void helper() { System.out.println("never called"); }
}

public class MiniJUnit {
    public static void main(String[] args) throws Exception {
        Object tests = new CalculatorTests();
        Method[] methods = CalculatorTests.class.getDeclaredMethods();
        java.util.Arrays.sort(methods, java.util.Comparator.comparing(Method::getName));
        for (Method m : methods) {
            if (m.isAnnotationPresent(Test.class)) m.invoke(tests);   // run only @Test methods
        }
    }
}
```

Output:

```text
addition passed
division passed
```

That's how JUnit works, in 10 lines. Built-in annotations: `@Override`, `@Deprecated`, `@SuppressWarnings`, `@FunctionalInterface`, `@SafeVarargs`.

## 5. Interview questions
1. **Why generics?** Type safety at compile time, no casts, reusable code.
2. **What is a bounded type?** `<T extends Number>` limits T to Number or its subclasses, so you can call Number's methods.
3. **Can a static method use the class's type parameter T?** No. T belongs to an instance; a static method must declare its own `<T>`.
4. **What is a raw type?** Using a generic class without type arguments (`List`). Allowed for old code; gives warnings.
5. **`transient` vs `static` in serialization?** Neither is saved. `transient` is your choice for an instance field; `static` belongs to the class.
6. **Deep copy using serialization?** Serialize and deserialize the object; you get a full independent copy (slow, but simple).
7. **How does Spring's `@Autowired` work?** At start-up Spring scans classes, reads annotations with reflection, creates objects and sets fields or constructor arguments.
8. **`Class.forName()` vs `.class`?** `forName("x")` loads a class by its **name string** at run time (and initialises it); `X.class` is known at compile time.
9. **What is `instanceof` vs `getClass() ==` in `equals`?** `instanceof` accepts subclasses; `getClass()` demands the exact same class. `getClass()` is safer for symmetry.
10. **Can annotations have values?** Yes: `@interface Role { String value(); int level() default 1; }` used as `@Role("admin")`.
