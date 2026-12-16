# 04 – Prototype Pattern

**Family:** Creational · **Practice:** [NeetCode – Prototype](https://neetcode.io/problems/prototype/question)

## Real-world scenarios (read this first)

> **In short:** use a Prototype when creating an object from scratch is **slow or long**, and you need **many similar objects** that differ only a little from a ready template.

### Where you will use it
1. **Document and form templates.** An "Offer letter" template has the company logo, layout, 15 standard paragraphs. HR copies it for each new employee and changes only name, role and salary.
2. **Game characters.** A level needs 200 soldiers. Loading the 3D model and textures for each takes time. Load one soldier, then `copy()` it 199 times and change only the position.
3. **Objects loaded from a database or network.** A product catalogue entry built from 5 tables. To show "the same product in another colour", copy the loaded object instead of running 5 queries again.
4. **Undo / snapshots.** Before a user edits a drawing or a form, save a deep copy. "Undo" puts the copy back.
5. **Default settings per customer.** A SaaS app keeps a "Basic plan" and "Pro plan" settings object. Each new customer gets a copy of the plan's settings, then changes their own.
6. **Spreadsheets and design tools.** "Duplicate slide", "duplicate row", "copy shape" in PowerPoint or Figma are Prototype: the object copies itself.

### Signs you need it
- You often write "create, then set the same 10 fields" to make near-identical objects.
- The constructor does heavy work (reads a file, hits the DB, parses a lot).
- You hold an object only as an interface and need another of the same real class.

### Don't use it when
- Objects are cheap to create and have few fields. `new` is simpler and safer than copying.

## 1. The problem
Sometimes making an object from scratch is **expensive** or **long**:
- it reads from a database or a file,
- it has 20 fields that you set the same way each time,
- you only have it as an interface (`Shape`) and don't know its real class, so you can't write `new`.

You just want "another one **like this one**".

## 2. The idea
> **Prototype:** create new objects by **copying (cloning)** an existing object, called the prototype. The object itself knows how to copy itself.

**Real life:** a photocopier. You don't rewrite the document; you copy it and change one line.

## 3. Class diagram

```mermaid
classDiagram
    class Shape {
        <<interface>>
        +copy() Shape
        +describe() String
    }
    class Circle {
        -int radius
        -String color
        +copy() Shape
    }
    class Rectangle {
        -int width
        -int height
        -String color
        +copy() Shape
    }
    Shape <|.. Circle
    Shape <|.. Rectangle
    class ShapeRegistry {
        -Map~String, Shape~ prototypes
        +add(String key, Shape s)
        +get(String key) Shape
    }
    ShapeRegistry o-- Shape : stores prototypes
```

The **registry** is optional: it keeps ready-made prototypes by name and hands out copies.

## 4. Shallow copy vs deep copy (the most asked part)

```mermaid
flowchart LR
    subgraph Shallow copy
    A1[original] --> L1[(tags list)]
    B1[copy] --> L1
    end
    subgraph Deep copy
    A2[original] --> L2[(tags list)]
    B2[copy] --> L3[(new tags list)]
    end
```

- **Shallow copy:** copies the fields. A field that is a reference (a `List`, another object) still points to the **same** object. Change one, both change.
- **Deep copy:** also copies the objects inside. The copy is fully independent.

`Object.clone()` does a **shallow** copy by default.

## 5. Code

```java
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

interface Shape {
    Shape copy();
    String describe();
}

class Circle implements Shape {
    int radius;
    String color;
    List<String> tags = new ArrayList<>();

    Circle(int radius, String color) {
        this.radius = radius;
        this.color = color;
        System.out.println("  (expensive setup for a new circle)");
    }

    private Circle(Circle other) {               // copy constructor: no expensive setup
        this.radius = other.radius;
        this.color = other.color;
        this.tags = new ArrayList<>(other.tags); // DEEP copy of the list
    }

    public Shape copy() { return new Circle(this); }

    public String describe() { return color + " circle r=" + radius + " tags=" + tags; }
}

class Rectangle implements Shape {
    int width, height;
    String color;

    Rectangle(int width, int height, String color) {
        this.width = width;
        this.height = height;
        this.color = color;
    }

    public Shape copy() { return new Rectangle(width, height, color); }

    public String describe() { return color + " rectangle " + width + "x" + height; }
}

class ShapeRegistry {
    private final Map<String, Shape> prototypes = new HashMap<>();
    void add(String key, Shape s) { prototypes.put(key, s); }
    Shape get(String key) { return prototypes.get(key).copy(); }   // always a copy
}

public class PrototypeDemo {
    public static void main(String[] args) {
        System.out.println("Creating prototypes:");
        Circle red = new Circle(10, "red");
        red.tags.add("round");

        ShapeRegistry registry = new ShapeRegistry();
        registry.add("red-circle", red);
        registry.add("blue-box", new Rectangle(4, 2, "blue"));

        System.out.println("Getting copies:");
        Circle c1 = (Circle) registry.get("red-circle");
        Circle c2 = (Circle) registry.get("red-circle");
        c2.radius = 25;
        c2.tags.add("big");

        System.out.println(red.describe());
        System.out.println(c1.describe());
        System.out.println(c2.describe());
        System.out.println(registry.get("blue-box").describe());
        System.out.println("c1 == c2? " + (c1 == c2));
    }
}
```

Output:

```text
Creating prototypes:
  (expensive setup for a new circle)
Getting copies:
red circle r=10 tags=[round]
red circle r=10 tags=[round]
red circle r=25 tags=[round, big]
blue rectangle 4x2
c1 == c2? false
```

The "expensive setup" ran only **once**. Changing `c2` (even its list) did not change `red` or `c1`, because the copy is deep.

## 6. The `Cloneable` way (what Java gives you)

```java
class Sheep implements Cloneable {
    String name;
    List<String> vaccines = new ArrayList<>();

    @Override
    public Sheep clone() {
        try {
            Sheep s = (Sheep) super.clone();          // shallow copy of all fields
            s.vaccines = new ArrayList<>(vaccines);   // make it deep by hand
            return s;
        } catch (CloneNotSupportedException e) {
            throw new AssertionError();
        }
    }
}
```

Without `implements Cloneable`, `super.clone()` throws `CloneNotSupportedException`. Many developers prefer a **copy constructor** (as in `Circle`), because `clone()` is easy to get wrong.

## 7. When to use it
- Creating an object is costly and copies are cheap.
- You need many objects that differ only a little from a template.
- You have an object as an interface and need another of the **same real class**.

| Pros | Cons |
|---|---|
| Skips expensive setup | Deep copy of nested objects is tricky |
| Copy without knowing the concrete class | Circular references are hard to copy |
| Ready-made templates with a registry | `Cloneable` API is awkward |

**In Java itself:** `Object.clone()`, `ArrayList.clone()`, copy constructors like `new ArrayList<>(list)`.

## 8. Interview questions
1. **Shallow vs deep copy?** Shallow copies references, so inner objects are shared. Deep copies inner objects too.
2. **`Cloneable` has no methods. Why does it exist?** It is a **marker interface**. `Object.clone()` checks it and throws `CloneNotSupportedException` if it's missing.
3. **Is `clone()` called on a constructor?** No. `super.clone()` copies memory; the constructor does **not** run.
4. **Prototype vs Builder?** Builder makes a new object step by step. Prototype copies an existing one.
5. **How do you stop a Singleton from being cloned?** Override `clone()` and throw `CloneNotSupportedException`.

## 9. Try yourself
1. Remove `new ArrayList<>(other.tags)` and use `other.tags` instead. Run it. What changes in the output, and why?
2. Write a `Document` prototype with `title`, `content` and a `List<String> comments`. Create a "Report template" and make 3 reports from it.
3. Write a `GameEnemy` with a `Weapon` object inside. Make a deep copy so that upgrading one enemy's weapon doesn't affect the others.
