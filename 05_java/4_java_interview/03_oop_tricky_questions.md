# 03 – OOP Tricky Questions

The basics are in [Part 3: OOP](../3_oops/01_class_object_constructor.md). This file is the **traps** interviewers use to check whether you really understand them.

## 1. Overloading vs overriding: the full rules

| | Overloading | Overriding |
|---|---|---|
| Where | Same class (or child) | Child class |
| Method name | Same | Same |
| Parameters | **Must differ** (number, type or order) | **Must be the same** |
| Return type | Anything | Same, or a **subclass** of it (covariant return) |
| Access | Anything | Same or **wider** (`protected` → `public` OK, not the reverse) |
| Exceptions | Anything | Same, narrower or none (no new/broader **checked** ones) |
| `static` / `private` / `final` | Can be overloaded | **Can't** be overridden |
| Decided at | Compile time (static binding) | Run time (dynamic dispatch) |

### Trap 1: the reference type picks the overload, the object picks the override

```java
class Animal {
    void sound() { System.out.println("Animal sound"); }
    static void info() { System.out.println("Animal info"); }
}

class Dog extends Animal {
    @Override
    void sound() { System.out.println("Bark"); }
    static void info() { System.out.println("Dog info"); }   // hides, does NOT override
}

public class DispatchDemo {
    static void feed(Animal a) { System.out.println("feeding an animal"); }
    static void feed(Dog d) { System.out.println("feeding a dog"); }

    public static void main(String[] args) {
        Animal a = new Dog();
        a.sound();     // override: decided by the OBJECT (Dog)
        a.info();      // static: decided by the REFERENCE (Animal)
        feed(a);       // overload: decided by the REFERENCE type at compile time
    }
}
```

Output:

```text
Bark
Animal info
feeding an animal
```

### Trap 2: overload resolution order
For `print(5)` Java picks, in this order: **exact match** (`int`) → **widening** (`long`, `float`, `double`) → **boxing** (`Integer`, `Object`) → **varargs** (`int...`).

```java
public class OverloadOrder {
    static void show(long x) { System.out.println("long"); }
    static void show(Integer x) { System.out.println("Integer"); }
    static void show(int... x) { System.out.println("varargs"); }
    static void show(Object x) { System.out.println("Object"); }

    public static void main(String[] args) {
        show(5);            // no show(int): widening to long wins over boxing
        show("hi");         // String is an Object
        show();             // only varargs can take zero arguments
    }
}
```

Output:

```text
long
Object
varargs
```

`show(null)` with both `show(String)` and `show(Object)` picks `String` (the **more specific** type). With `show(String)` and `show(Integer)` it's a compile error (ambiguous).

### Trap 3: fields are not polymorphic

```java
class Parent { String name = "parent"; String getName() { return name; } }
class Child extends Parent { String name = "child"; String getName() { return name; } }

public class FieldHiding {
    public static void main(String[] args) {
        Parent p = new Child();
        System.out.println(p.name);        // field: reference type
        System.out.println(p.getName());   // method: object type
    }
}
```

Output:

```text
parent
child
```

## 2. Constructors: order of execution

```java
class A {
    static { System.out.println("1. A static block"); }
    { System.out.println("3. A instance block"); }
    A() { System.out.println("4. A constructor"); }
}

class B extends A {
    static { System.out.println("2. B static block"); }
    { System.out.println("5. B instance block"); }
    B() {
        super();                                   // added by the compiler if you don't write it
        System.out.println("6. B constructor");
    }
}

public class InitOrder {
    public static void main(String[] args) {
        new B();
        System.out.println("--- second object ---");
        new B();
    }
}
```

Output:

```text
1. A static block
2. B static block
3. A instance block
4. A constructor
5. B instance block
6. B constructor
--- second object ---
3. A instance block
4. A constructor
5. B instance block
6. B constructor
```

Rules: static blocks run **once**, parent first. For each object: parent's instance block + constructor, then child's.

- **Can a constructor call an overridable method?** It can, but it's dangerous: the child's version runs **before** the child's fields are initialised.
- **Is a constructor inherited?** No. But the child's constructor always calls a parent constructor first (`super()` by default). If the parent has **no** no-arg constructor, the child must call `super(args)` explicitly or it won't compile.

## 3. Abstract class vs interface (Java 8+ answer)

| | Abstract class | Interface |
|---|---|---|
| Methods | Abstract and normal | Abstract; `default` and `static` (Java 8); `private` (Java 9) |
| Fields | Any | Only `public static final` constants |
| Constructor | Yes | No |
| Multiple | A class extends **one** | A class implements **many** |
| State | Can hold object state | No object state |
| Use when | Related classes share **code and state** ("is-a") | Unrelated classes share a **capability** ("can-do": `Comparable`, `Runnable`) |

**Diamond problem with default methods:** if a class implements two interfaces that both have the same `default` method, it **must** override it, and can pick one with `InterfaceName.super.method()`.

```java
interface Camera { default String start() { return "camera on"; } }
interface Phone { default String start() { return "phone on"; } }

class SmartPhone implements Camera, Phone {
    @Override
    public String start() { return Phone.super.start() + " + " + Camera.super.start(); }
}

public class DiamondDemo {
    public static void main(String[] args) {
        System.out.println(new SmartPhone().start());
    }
}
```

Output:

```text
phone on + camera on
```

## 4. `equals()` and `hashCode()` contract
1. If `a.equals(b)` is true, then `a.hashCode() == b.hashCode()` **must** be true.
2. Equal hash codes do **not** mean the objects are equal (collisions are allowed).
3. Override **both** or neither.

What breaks if you override only `equals()`:

```java
import java.util.HashSet;
import java.util.Objects;
import java.util.Set;

class EmpNoHash {
    int id;
    EmpNoHash(int id) { this.id = id; }
    @Override public boolean equals(Object o) {
        return o instanceof EmpNoHash e && e.id == id;
    }
}

class Emp {
    int id;
    Emp(int id) { this.id = id; }
    @Override public boolean equals(Object o) {
        return o instanceof Emp e && e.id == id;
    }
    @Override public int hashCode() { return Objects.hash(id); }
}

public class HashContract {
    public static void main(String[] args) {
        Set<EmpNoHash> bad = new HashSet<>();
        bad.add(new EmpNoHash(1));
        bad.add(new EmpNoHash(1));
        System.out.println("without hashCode: " + bad.size());

        Set<Emp> good = new HashSet<>();
        good.add(new Emp(1));
        good.add(new Emp(1));
        System.out.println("with hashCode: " + good.size());
    }
}
```

Output:

```text
without hashCode: 2
with hashCode: 1
```

Without `hashCode()`, the two "equal" objects land in **different buckets**, so the set never even calls `equals()`.

## 5. How to make an immutable class
1. Make the class `final` (no subclass can add setters).
2. Make all fields `private final`.
3. No setters.
4. Set everything in the constructor, and **copy** mutable inputs (defensive copy).
5. Return **copies** (or unmodifiable views) of mutable fields from getters.

```java
import java.util.ArrayList;
import java.util.List;

final class Employee {
    private final String name;
    private final List<String> skills;

    Employee(String name, List<String> skills) {
        this.name = name;
        this.skills = new ArrayList<>(skills);      // copy IN
    }

    String getName() { return name; }
    List<String> getSkills() { return List.copyOf(skills); }   // copy OUT (read-only)
}

public class ImmutableDemo {
    public static void main(String[] args) {
        List<String> input = new ArrayList<>(List.of("Java"));
        Employee e = new Employee("Gokul", input);
        input.add("Hacking");                       // changing the original list
        System.out.println(e.getSkills());
        try {
            e.getSkills().add("Python");
        } catch (UnsupportedOperationException ex) {
            System.out.println("can't change skills");
        }
    }
}
```

Output:

```text
[Java]
can't change skills
```

Java 16+ **records** give you most of this for free: `record Point(int x, int y) {}` (but you still need defensive copies for list fields).

## 6. More questions
1. **Can we override a private method?** No. It's not visible to the child; a method with the same name in the child is a new method.
2. **Can an abstract class have a constructor?** Yes. It runs when a subclass object is created (to set up the shared fields).
3. **Can an abstract class have no abstract methods?** Yes. It just can't be instantiated (example: `HttpServlet`).
4. **Can a class be both `abstract` and `final`?** No. Abstract needs a child; final forbids one.
5. **What is a marker interface?** An interface with no methods that tags a class for the JVM or a library: `Serializable`, `Cloneable`, `RandomAccess`. Annotations are the modern alternative.
6. **Association vs aggregation vs composition?** Association: uses another object. Aggregation: has-a, the part can live alone (Department has Teachers). Composition: owns it, the part dies with the whole (House has Rooms).
7. **What is the Liskov principle in one line?** A child object must be usable anywhere its parent is, without surprises (a `Square` that breaks `Rectangle.setWidth` is a violation).
8. **What is covariant return type?** An overriding method may return a **subclass** of the parent's return type: `Animal create()` → `Dog create()`.
9. **What is `Object` class's methods?** `equals`, `hashCode`, `toString`, `getClass`, `clone`, `wait`, `notify`, `notifyAll`, (`finalize`, deprecated).
10. **Why prefer composition over inheritance?** Inheritance ties the child to the parent's internals and is fixed at compile time. Composition can swap the part at run time (Strategy pattern) and doesn't break when the parent changes.
