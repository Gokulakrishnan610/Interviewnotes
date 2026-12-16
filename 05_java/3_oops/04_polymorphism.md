# 04 – Polymorphism

**Polymorphism** = one name, many forms.

| | Overloading | Overriding |
|---|---|---|
| Where | Usually the same class | Parent and child |
| Parameters | Must be **different** | Must be the **same** |
| Return type | Can differ, but that alone isn't enough | Same, or a subclass |
| Decided | At **compile time** | At **run time** |
| Also called | Static binding | Dynamic binding |

Overloading is in Core Java file 10. This file is about overriding.

## 1. A parent reference holding a child object

```java
class Animal {
    void sound() { System.out.println("some sound"); }
}

class Dog extends Animal {
    @Override
    void sound() { System.out.println("Bow"); }
    void fetch() { System.out.println("fetching"); }
}

class Cat extends Animal {
    @Override
    void sound() { System.out.println("Meow"); }
}

public class PolymorphismDemo {
    public static void main(String[] args) {
        Animal[] animals = {new Dog(), new Cat(), new Animal()};
        for (Animal a : animals) {
            a.sound();                     // the OBJECT decides which version runs
        }

        Animal a = new Dog();              // upcasting: automatic
        // a.fetch();                      // compile error: the REFERENCE type is Animal
        if (a instanceof Dog) {            // check before downcasting
            Dog d = (Dog) a;
            d.fetch();
        }
    }
}
```

Output:

```text
Bow
Meow
some sound
fetching
```

**Golden rule:** the **reference type** decides what you *can* call. The **object type** decides which version *runs*.

Casting to the wrong type, such as `(Dog) new Cat()` through an `Animal` reference, throws `ClassCastException`.

## 2. What cannot be overridden?

| | Can it be overridden? |
|---|---|
| `private` method | No, the child can't see it |
| `static` method | No. The child's version only **hides** it |
| `final` method | No |
| Field (variable) | No, fields are chosen by the reference type |

```java
class Parent {
    int x = 10;
    static void hi() { System.out.println("parent static"); }
    void show() { System.out.println("parent show"); }
}

class Child extends Parent {
    int x = 20;
    static void hi() { System.out.println("child static"); }
    @Override
    void show() { System.out.println("child show"); }
}

public class TrickyOutput {
    public static void main(String[] args) {
        Parent p = new Child();
        System.out.println(p.x);     // field: the reference type decides
        p.hi();                      // static: the reference type decides
        p.show();                    // normal method: the object decides
    }
}
```

Output:

```text
10
parent static
child show
```

This is a favourite "guess the output" question.

## Rules for overriding
- Same name and same parameters.
- The child's access cannot be more restricted (`public` cannot become `private`).
- The child cannot throw **new or broader checked** exceptions.
- Always write `@Override`, so the compiler catches spelling mistakes.

## Solved problem: total area of different shapes

```java
class Shape {
    double area() { return 0; }
}

class Circle extends Shape {
    double r;
    Circle(double r) { this.r = r; }
    @Override
    double area() { return Math.PI * r * r; }
}

class Rectangle extends Shape {
    double l, w;
    Rectangle(double l, double w) { this.l = l; this.w = w; }
    @Override
    double area() { return l * w; }
}

public class ShapesDemo {
    public static void main(String[] args) {
        Shape[] shapes = {new Circle(2), new Rectangle(3, 4)};
        double total = 0;
        for (Shape s : shapes) total += s.area();
        System.out.printf("%.2f%n", total);
    }
}
```

Output:

```text
24.57
```

To add a `Triangle`, you write one new class, and the loop does **not** change. That is why polymorphism is useful.

## Try yourself
Create a `Notification` class with `send()`, and override it in `Email` and `Sms`.
