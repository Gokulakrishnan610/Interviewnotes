# 05 – Polymorphism and Duck Typing

**Polymorphism** = one name, many forms. The same call does different things for different objects.

**Real life:** you press "play" on a music app, a video app and a game. The button is the same, and the result is different.

## 1. You already use it

```python
print(len("hello"))          # counts letters
print(len([1, 2, 3]))        # counts items
print(5 + 3)                 # adds
print("5" + "3")             # joins
```

Output:

```text
5
3
8
53
```

## 2. Method overriding: the child gives its own version

```python
class Animal:
    def sound(self):
        print("some sound")

class Dog(Animal):
    def sound(self):
        print("Bow")

class Cat(Animal):
    def sound(self):
        print("Meow")

class Fish(Animal):
    pass                        # no version of its own: uses the parent's

for animal in [Dog(), Cat(), Fish()]:
    animal.sound()              # the OBJECT decides which version runs
```

Output:

```text
Bow
Meow
some sound
```

```text
Dog().sound()    looks in Dog    found  → Bow
Cat().sound()    looks in Cat    found  → Meow
Fish().sound()   looks in Fish   no  →  looks in Animal  → some sound
```

## 3. Duck typing: no parent needed

> "If it walks like a duck and quacks like a duck, it is a duck."

Python doesn't check the **type**. It only checks whether the object **has the method**. In Java, these classes would need a common parent or interface.

```python
class Duck:
    def speak(self):
        print("Quack")

class Robot:                    # no relation to Duck
    def speak(self):
        print("Beep")

class Stone:
    pass

def make_it_speak(thing):
    thing.speak()               # works for anything that has speak()

make_it_speak(Duck())
make_it_speak(Robot())
try:
    make_it_speak(Stone())
except AttributeError as e:
    print(e)
```

Output:

```text
Quack
Beep
'Stone' object has no attribute 'speak'
```

## 4. Method overloading: Python doesn't have it

In Java, you can write `add(int, int)` and `add(int, int, int)`. In Python, the **second one replaces the first**.

```python
class Calc:
    def add(self, a, b):
        return a + b

    def add(self, a, b, c):         # replaces the one above
        return a + b + c

c = Calc()
print(c.add(1, 2, 3))
try:
    print(c.add(1, 2))
except TypeError as e:
    print(e)
```

Output:

```text
6
Calc.add() missing 1 required positional argument: 'c'
```

**Two ways to get the same effect:**

```python
class Calc:
    def add(self, a, b, c=0):           # way 1: a default value
        return a + b + c

    def add_all(self, *numbers):        # way 2: any number of values
        total = 0
        for n in numbers:
            total += n
        return total

c = Calc()
print(c.add(1, 2), c.add(1, 2, 3))
print(c.add_all(1, 2), c.add_all(1, 2, 3, 4, 5))
```

Output:

```text
3 6
3 15
```

## 5. Operator overloading: making `+` work on your objects

Python lets you decide what `+`, `==` or `<` means for your class. Java doesn't. `a + b` calls `a.__add__(b)`.

```python
class Money:
    def __init__(self, rupees):
        self.rupees = rupees

    def __add__(self, other):              # runs on: a + b
        return Money(self.rupees + other.rupees)

    def __str__(self):                     # runs on: print(a)
        return "Rs." + str(self.rupees)

a = Money(100)
b = Money(250)
print(a + b)
```

Output:

```text
Rs.350
```

The full list of these special methods is on [page 07](07_special_methods.md).

## Overloading vs overriding

| | Overloading | Overriding |
|---|---|---|
| Where | Same class | Parent and child |
| Parameters | Different | Usually the same |
| In Python? | **No**, use defaults or `*args` | **Yes** |
| In Java, decided at | Compile time | Run time |

## Java vs Python

| | Java | Python |
|---|---|---|
| Overriding | Yes, with `@Override` | Yes, just write the method again (no compiler check) |
| Overloading | Yes | No, the last one wins |
| Operator overloading | No (only `+` for String) | Yes, `__add__`, `__eq__`, ... |
| Must share a parent or interface? | Yes | No, duck typing |
| Reference type limits what you can call | Yes, you need a cast | No, there is no casting |
| Calling a missing method | Compile error | `AttributeError` while running |
| Fields and static methods | Chosen by the reference type | Chosen by the object, like everything else |

## Solved problem: total area of different shapes

```python
class Shape:
    def area(self):
        return 0

class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):
        return 3.14 * self.r * self.r

class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

shapes = [Circle(2), Rectangle(3, 4)]
total = 0
for s in shapes:
    total += s.area()
print(round(total, 2))
```

Output:

```text
24.56
```

To add a `Triangle`, you write one new class, and the loop does **not** change. That is why polymorphism is useful.

**Without polymorphism**, you would write `if type(s) == Circle: ... elif type(s) == Rectangle: ...` and edit it for every new shape.

## Interview questions
1. **What is polymorphism?** The same call gives different behaviour, depending on the object.
2. **What is duck typing?** Python cares about what an object can do, not what type it is.
3. **Does Python support method overloading?** No. The last definition replaces the earlier ones. Use default values or `*args`.
4. **What is overriding?** A child writes its own version of a parent's method.
5. **How do you still use the parent's version?** `super().method()`.
6. **What is operator overloading?** Giving `+`, `==`, `<` a meaning for your class with methods such as `__add__`.
7. **Is Python's polymorphism decided at compile time or run time?** At run time. Python finds the method when the line runs.

## Try yourself
1. Create a `Notification` class with `send()`, and override it in `Email` and `Sms`.
2. Add `__add__` to a `Time` class so that 1 h 40 min + 0 h 30 min = 2 h 10 min.
