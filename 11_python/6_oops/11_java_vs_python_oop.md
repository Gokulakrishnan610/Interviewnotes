# 11 – Java vs Python OOP: All the Differences

The ideas are the same in both languages. Only the way you write them changes. If you know the [Java OOP pages](../../05_java/3_oops/01_class_object_constructor.md), this page is the quick bridge.

## 1. The big table

| Topic | Java | Python |
|---|---|---|
| Create an object | `new Student("Arun")` | `Student("Arun")` |
| Constructor | `Student(String name) { }` | `def __init__(self, name):` |
| Current object | `this`, automatic | `self`, written as the first parameter |
| Fields | Declared with a type | Created by `self.name = name` |
| Many constructors | Overloading | Default values, `@classmethod` |
| Shared variable | `static` | A variable in the class body |
| Static method | `static` | `@staticmethod` |
| Private | `private` | `__name` (renamed, not locked) |
| Protected | `protected` | `_name` (only an agreement) |
| Getter and setter | `getMarks()`, `setMarks()` | `@property` |
| Inherit | `extends` | `class Dog(Animal)` |
| Call the parent's constructor | `super(name);` | `super().__init__(name)` |
| Multiple parent classes | No | Yes, with the MRO |
| Overriding | Yes, `@Override` | Yes |
| Overloading | Yes | No, the last one wins |
| Operator overloading | No | Yes, `__add__`, `__eq__` |
| Abstract class | `abstract class` | `ABC` + `@abstractmethod` |
| Interface | `interface`, `implements` | An `ABC` with only abstract methods |
| Print an object | `toString()` | `__str__` |
| Compare content | `equals()` | `==` with `__eq__` |
| Compare identity | `==` | `is` |
| Check the type | `instanceof` | `isinstance()` |
| No value | `null` | `None` |
| Cannot change or extend | `final` | No keyword, only agreements |
| Types checked | Before running (compiler) | While running |

**The trap to remember:** `==` in Java compares **addresses** for objects. `==` in Python compares **content**, and `is` compares the object itself.

## 2. The same program in both languages

**Java**

```java
abstract class Vehicle {
    private String number;
    static int count = 0;

    Vehicle(String number) {
        this.number = number;
        count++;
    }

    String getNumber() { return number; }

    abstract int rate();

    int fee(int hours) { return hours * rate(); }

    @Override
    public String toString() { return number + " Rs." + rate() + "/hour"; }
}

class Car extends Vehicle {
    Car(String number) { super(number); }
    @Override
    int rate() { return 20; }
}

class Bike extends Vehicle {
    Bike(String number) { super(number); }
    @Override
    int rate() { return 10; }
}

public class Main {
    public static void main(String[] args) {
        Vehicle[] list = {new Car("TN01"), new Bike("TN02")};
        for (Vehicle v : list) {
            System.out.println(v + " -> " + v.fee(3));
        }
        System.out.println("Total " + Vehicle.count);
    }
}
```

**Python**

```python
from abc import ABC, abstractmethod

class Vehicle(ABC):
    count = 0

    def __init__(self, number):
        self.__number = number
        Vehicle.count += 1

    def get_number(self):
        return self.__number

    @abstractmethod
    def rate(self):
        pass

    def fee(self, hours):
        return hours * self.rate()

    def __str__(self):
        return f"{self.__number} Rs.{self.rate()}/hour"

class Car(Vehicle):                    # no __init__ needed: it is inherited
    def rate(self):
        return 20

class Bike(Vehicle):
    def rate(self):
        return 10

for v in [Car("TN01"), Bike("TN02")]:
    print(v, "->", v.fee(3))
print("Total", Vehicle.count)
```

Both print:

```text
TN01 Rs.20/hour -> 60
TN02 Rs.10/hour -> 30
Total 2
```

### Line by line

| Java | Python | What changed |
|---|---|---|
| `abstract class Vehicle` | `class Vehicle(ABC)` | Import `ABC` first |
| `private String number;` | `self.__number` in `__init__` | No declaration, no type |
| `static int count` | `count = 0` in the class | No keyword |
| `count++` | `Vehicle.count += 1` | You must name the class; Python has no `++` |
| `hours * rate()` | `hours * self.rate()` | `self.` is needed for methods too |
| `Car(String n) { super(n); }` | Nothing | `__init__` is inherited |
| `Vehicle[] list` | A normal list | Any types together |

## 3. Mistakes Java people make in Python

| Mistake | What happens | Correct |
|---|---|---|
| `a = new Student()` | `SyntaxError` | `a = Student()` |
| `def show():` | `TypeError` when you call it | `def show(self):` |
| `marks = m` in a method | Saved nowhere | `self.marks = m` |
| `show()` inside another method | `NameError` | `self.show()` |
| Two `__init__` methods | Only the last one works | Default values |
| Forgetting `super().__init__()` | The parent's attributes are missing | Call it first |
| `super.eat()` | `AttributeError` | `super().eat()` |
| Checking `a is b` for content | Wrong answer | `a == b` with `__eq__` |

## Interview questions
1. **Is Python fully object-oriented?** Everything in Python is an object, even numbers and functions. But it doesn't force you to write classes, and private data isn't truly locked.
2. **Which one is stricter?** Java. Its compiler finds missing methods, wrong types and private access before the program runs.
3. **What can Python do that Java can't?** Multiple inheritance with classes, operator overloading, duck typing, adding attributes to an object while running.
4. **What can Java do that Python can't?** Method overloading, real `private` and `final`, interfaces as a keyword, checked exceptions.
5. **Why does Python need `self` but Java doesn't need `this`?** Python passes the object as a normal first argument. Its designers prefer to show it: "explicit is better than implicit".
6. **`==` in Java vs Python?** Address vs content. Python's `is` matches Java's `==` for objects.
