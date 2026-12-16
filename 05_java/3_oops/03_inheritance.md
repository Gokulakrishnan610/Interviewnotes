# 03 – Inheritance

**Inheritance** = a class gets the fields and methods of another class. It shows an **is-a** relationship: a Dog **is an** Animal.

```java
class Animal {
    String name;

    Animal(String name) {
        this.name = name;
        System.out.println("Animal constructor");
    }

    void eat() {
        System.out.println(name + " eats");
    }
}

class Dog extends Animal {
    Dog(String name) {
        super(name);                 // calls the parent's constructor: must come first
        System.out.println("Dog constructor");
    }

    void bark() {
        System.out.println(name + " barks");
    }

    @Override
    void eat() {
        super.eat();                 // the parent's version
        System.out.println("...bones");
    }
}

public class InheritanceDemo {
    public static void main(String[] args) {
        Dog d = new Dog("Tommy");
        d.eat();
        d.bark();
    }
}
```

Output:

```text
Animal constructor
Dog constructor
Tommy eats
...bones
Tommy barks
```

The **parent's constructor always runs first**. If you don't write `super(...)`, Java adds `super()`. That fails to compile if the parent has no empty constructor.

## Types of inheritance

```mermaid
flowchart TD
    subgraph Single
      A1[A] --> B1[B]
    end
    subgraph Multilevel
      A2[A] --> B2[B] --> C2[C]
    end
    subgraph Hierarchical
      A3[A] --> B3[B]
      A3 --> C3[C]
    end
```

**Multiple inheritance with classes** (`class C extends A, B`) is **not allowed**.

### Why? The diamond problem

```
      A: show()
     /         \
 B: show()   C: show()
     \         /
      D: which show() ???
```

Java avoids the confusion by allowing only one parent class. A class can implement many **interfaces**. If two of them have the same default method, the class **must** override it.

## `this` vs `super`

| `this` | `super` |
|---|---|
| The current object | The parent part of the object |
| `this()` calls another constructor of this class | `super()` calls the parent's constructor |

## is-a vs has-a

| | Inheritance (is-a) | Composition (has-a) |
|---|---|---|
| Example | Car **is a** Vehicle | Car **has an** Engine |
| Code | `class Car extends Vehicle` | `class Car { Engine engine; }` |
| Connection | Strong, fixed | Loose, easy to swap |

**Advice:** prefer composition. Use inheritance only when "is-a" is really true.

## Solved problem: employee salaries

```java
class Employee {
    String name;
    double basic;

    Employee(String name, double basic) {
        this.name = name;
        this.basic = basic;
    }

    double salary() {
        return basic;
    }
}

class Manager extends Employee {
    double bonus;

    Manager(String name, double basic, double bonus) {
        super(name, basic);
        this.bonus = bonus;
    }

    @Override
    double salary() {
        return super.salary() + bonus;
    }
}

public class SalaryDemo {
    public static void main(String[] args) {
        Employee[] team = {new Employee("Arun", 30000), new Manager("Priya", 50000, 10000)};
        double total = 0;
        for (Employee e : team) {
            System.out.println(e.name + " " + e.salary());
            total += e.salary();
        }
        System.out.println("Total " + total);
    }
}
```

Output:

```text
Arun 30000.0
Priya 60000.0
Total 90000.0
```

## Interview questions
1. **Are private members inherited?** They exist inside the child object, but the child cannot use them directly.
2. **Are constructors inherited?** No, but the child calls the parent's with `super()`.
3. **What is the parent of all classes?** `Object`.

## Try yourself
Create `Shape` → `Square` with an `area()` method, where the parent returns 0.
