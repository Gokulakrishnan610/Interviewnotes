# 04 – Inheritance and `super()`

**Inheritance** = a class gets the attributes and methods of another class. It shows an **is-a** relationship: a Dog **is an** Animal.

- **Parent** class: also called base or super class.
- **Child** class: also called derived or sub class.

## 1. A simple example

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(self.name, "eats")

class Dog(Animal):                  # Dog gets everything Animal has
    def bark(self):
        print(self.name, "barks")

d = Dog("Tommy")
d.eat()                 # from Animal
d.bark()                # its own
```

Output:

```text
Tommy eats
Tommy barks
```

`Dog` has no `__init__`, so Python uses the one from `Animal`.

## 2. `super()`: calling the parent

If the child writes its **own** `__init__`, the parent's `__init__` does **not** run by itself. You must call it with `super().__init__(...)`.

```python
class Animal:
    def __init__(self, name):
        self.name = name
        print("Animal init")

    def eat(self):
        print(self.name, "eats")

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)          # let the parent set the name
        self.breed = breed
        print("Dog init")

    def eat(self):                      # override: replace the parent's version
        super().eat()                   # ...but use it too
        print("...bones")

d = Dog("Tommy", "Labrador")
d.eat()
print(d.name, d.breed)
```

Output:

```text
Animal init
Dog init
Tommy eats
...bones
Tommy Labrador
```

### Mistake: forgetting `super().__init__()`

```python
class Animal:
    def __init__(self, name):
        self.name = name

class Dog(Animal):
    def __init__(self, name, breed):
        self.breed = breed              # forgot super().__init__(name)

d = Dog("Tommy", "Labrador")
print(d.breed)
try:
    print(d.name)
except AttributeError as e:
    print(e)
```

Output:

```text
Labrador
'Dog' object has no attribute 'name'
```

Java adds `super()` for you. Python doesn't.

## 3. Types of inheritance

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
    subgraph Multiple
      A4[A] --> C4[C]
      B4[B] --> C4
    end
```

| Type | Code | Example |
|---|---|---|
| Single | `class B(A)` | Dog from Animal |
| Multilevel | `class B(A)`, `class C(B)` | Animal → Dog → Puppy |
| Hierarchical | `class B(A)`, `class C(A)` | Dog and Cat from Animal |
| **Multiple** | `class C(A, B)` | A smartphone is a phone **and** a camera |
| Hybrid | A mix of these | |

## 4. Multiple inheritance (Java can't do this with classes)

```python
class Phone:
    def call(self):
        print("calling")

class Camera:
    def click(self):
        print("photo taken")

class SmartPhone(Phone, Camera):        # two parents
    def play_game(self):
        print("playing")

s = SmartPhone()
s.call()
s.click()
s.play_game()
```

Output:

```text
calling
photo taken
playing
```

### The diamond problem and MRO

```
      A: show()
     /         \
 B: show()   C: show()
     \         /
      D: which show() ???
```

Java avoids this by allowing one parent class. Python allows it and follows a fixed order, the **MRO (Method Resolution Order)**: the class itself, then its parents **from left to right**, and a common parent **last**.

```python
class A:
    def show(self):
        print("A")

class B(A):
    def show(self):
        print("B")

class C(A):
    def show(self):
        print("C")

class D(B, C):          # B is written first
    pass

D().show()
for cls in D.__mro__:   # the search order
    print(cls.__name__, end=" ")
print()
```

Output:

```text
B
D B C A object
```

Python looks in D → B and finds `show`, so it stops there. If you write `class D(C, B)`, the answer becomes `C`.

### `super()` follows the MRO

With several parents, `super()` means "the **next class in the MRO**", not simply "my parent".

```python
class A:
    def __init__(self):
        print("A")

class B(A):
    def __init__(self):
        print("B")
        super().__init__()       # the next one is C, not A!

class C(A):
    def __init__(self):
        print("C")
        super().__init__()

class D(B, C):
    def __init__(self):
        print("D")
        super().__init__()

D()
```

Output:

```text
D
B
C
A
```

Each class runs exactly **once**.

## 5. `isinstance` and `issubclass`

```python
class Animal:
    pass

class Dog(Animal):
    pass

d = Dog()
print(isinstance(d, Dog))         # is d a Dog?
print(isinstance(d, Animal))      # also an Animal
print(type(d) == Animal)          # exact type only
print(issubclass(Dog, Animal))    # is the class a child?
```

Output:

```text
True
True
False
True
```

## 6. is-a vs has-a

| | Inheritance (is-a) | Composition (has-a) |
|---|---|---|
| Example | Car **is a** Vehicle | Car **has an** Engine |
| Code | `class Car(Vehicle)` | `self.engine = Engine()` |
| Connection | Strong, fixed | Loose, easy to swap |

```python
class Engine:
    def start(self):
        print("engine on")

class Car:
    def __init__(self):
        self.engine = Engine()       # a Car HAS an Engine

    def drive(self):
        self.engine.start()
        print("driving")

Car().drive()
```

Output:

```text
engine on
driving
```

**Advice:** prefer composition. Use inheritance only when "is-a" is really true.

## Java vs Python

| | Java | Python |
|---|---|---|
| Syntax | `class Dog extends Animal` | `class Dog(Animal)` |
| Parent constructor | `super(name);` must be first, and `super()` is added automatically | `super().__init__(name)`, anywhere, **never automatic** |
| Parent method | `super.eat()` | `super().eat()` (with brackets) |
| Multiple parent classes | Not allowed | Allowed, using the MRO |
| Are constructors inherited? | No | Yes, `__init__` is inherited if the child has none |
| Stop inheritance | `final class` | No keyword (`@final` is only a hint) |
| Check the type | `d instanceof Dog` | `isinstance(d, Dog)` |
| Root of all classes | `Object` | `object` |

## Solved problem: employee salaries

```python
class Employee:
    def __init__(self, name, basic):
        self.name = name
        self.basic = basic

    def salary(self):
        return self.basic

class Manager(Employee):
    def __init__(self, name, basic, bonus):
        super().__init__(name, basic)
        self.bonus = bonus

    def salary(self):
        return super().salary() + self.bonus

team = [Employee("Arun", 30000), Manager("Priya", 50000, 10000)]
total = 0
for e in team:
    print(e.name, e.salary())
    total += e.salary()
print("Total", total)
```

Output:

```text
Arun 30000
Priya 60000
Total 90000
```

## Interview questions
1. **What is inheritance?** A child class reuses and extends a parent class.
2. **What does `super()` do?** It calls the next class in the MRO. With one parent, that is the parent.
3. **What if the child has `__init__` and doesn't call `super().__init__()`?** The parent's attributes are never created, so using them raises `AttributeError`.
4. **Does Python support multiple inheritance?** Yes: `class C(A, B)`.
5. **What is the MRO?** The order in which Python searches classes for a method. See it with `D.__mro__`. The algorithm is called **C3 linearisation**.
6. **How does Python solve the diamond problem?** With the MRO: left to right, and the common parent comes once, after its children.
7. **Can a child use `__private` data of its parent?** Not with that name, because it was renamed to `_Parent__x`. Use `_x` or a method.
8. **`isinstance(d, Animal)` vs `type(d) == Animal`?** `isinstance` is also true for child classes.
9. **What is the parent of all classes?** `object`.

## Try yourself
1. Create `Shape` → `Square` with an `area()` method, where the parent returns 0.
2. Create `Person` → `Student` → `Leader`, each adding one attribute and using `super().__init__()`.
