# 27 – OOP Quick Summary

**New to OOP?** This page is a fast summary. Start with the full [OOP section](../6_oops/01_class_object_init_self.md): 12 pages from class and object, with `self` explained step by step, Java comparisons and interview questions.

## Class and object
A **class** is a blueprint; an **object** is one thing built from it. `__init__` is the constructor; `self` is the object being created or used (Python's `this`, written explicitly).

```python
class Student:
    college = "REC"                       # class variable: shared by all students

    def __init__(self, name, marks):
        self.name = name                  # instance variables: one per object
        self.marks = marks

    def grade(self):
        return "A" if self.marks >= 90 else "B" if self.marks >= 75 else "C"

    def __str__(self):                    # what print() shows
        return f"{self.name} ({self.marks}) from {self.college}"

s1 = Student("GK", 92)
s2 = Student("Anu", 81)
print(s1, "|", s2.grade())
Student.college = "Rajalakshmi"           # changes it for every object
print(s1.college, s2.college)
```

Output:

```text
GK (92) from REC | B
Rajalakshmi Rajalakshmi
```

## The four pillars

### 1. Encapsulation: keep data and the code that changes it together
Python has no `private` keyword. By convention, `_name` means "internal", and `__name` is **name-mangled** (renamed to `_Class__name`) so it is hard to reach from outside. `@property` gives controlled access.

```python
class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance          # "private"

    @property
    def balance(self):                    # read like an attribute: acc.balance
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")
        self.__balance += amount

acc = Account("GK", 100)
acc.deposit(50)
print(acc.balance)
try:
    print(acc.__balance)
except AttributeError as e:
    print("AttributeError")
print(acc._Account__balance)              # still reachable: Python trusts you
```

Output:

```text
150
AttributeError
150
```

### 2. Inheritance: a child class reuses a parent class

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."

    def intro(self):
        return f"{self.name} says {self.speak()}"

class Dog(Animal):
    def speak(self):                      # override
        return "Woof"

class Puppy(Dog):
    def __init__(self, name, age):
        super().__init__(name)            # call the parent constructor
        self.age = age

    def speak(self):
        return super().speak() + "!"      # extend the parent's method

p = Puppy("Tommy", 1)
print(p.intro(), p.age)
print(isinstance(p, Animal), issubclass(Puppy, Dog), Puppy.__mro__[1].__name__)
```

Output:

```text
Tommy says Woof! 1
True True Dog
```

### Multiple inheritance and the MRO
A class can have several parents. Python decides which method to use with the **Method Resolution Order** (C3 linearisation): left to right, each class before its parents. This solves the "diamond problem".

```python
class A:
    def hello(self):
        return "A"

class B(A):
    def hello(self):
        return "B"

class C(A):
    def hello(self):
        return "C"

class D(B, C):
    pass

print(D().hello(), [k.__name__ for k in D.__mro__])
```

Output:

```text
B ['D', 'B', 'C', 'A', 'object']
```

### 3. Polymorphism: the same call, different behaviour

```python
class Shape:
    def area(self):
        raise NotImplementedError

class Circle(Shape):
    def __init__(self, r):
        self.r = r
    def area(self):
        return round(3.14159 * self.r ** 2, 2)

class Square(Shape):
    def __init__(self, s):
        self.s = s
    def area(self):
        return self.s * self.s

for shape in [Circle(1), Square(3)]:
    print(type(shape).__name__, shape.area())
print(len("abc"), len([1, 2]), 2 + 3, "a" + "b")   # built-in polymorphism
```

Output:

```text
Circle 3.14
Square 9
3 2 5 ab
```

**Duck typing:** Python doesn't check the type, only whether the object has the method. "If it walks like a duck and quacks like a duck, it's a duck."

Python has **no method overloading** (a second `def` with the same name replaces the first). Use default arguments or `*args` instead.

### 4. Abstraction: hide details behind a required interface

```python
from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class UPI(Payment):
    def pay(self, amount):
        return f"Paid {amount} by UPI"

print(UPI().pay(500))
try:
    Payment()
except TypeError:
    print("can't create an abstract class")
```

Output:

```text
Paid 500 by UPI
can't create an abstract class
```

## Instance, class and static methods

| | First parameter | Can use | Typical use |
|---|---|---|---|
| Instance method | `self` | object and class data | Most methods |
| `@classmethod` | `cls` | class data | Alternative constructors |
| `@staticmethod` | none | nothing automatic | Helper that belongs with the class |

```python
class Date:
    def __init__(self, d, m, y):
        self.d, self.m, self.y = d, m, y

    @classmethod
    def from_string(cls, s):              # another way to build a Date
        d, m, y = map(int, s.split("-"))
        return cls(d, m, y)

    @staticmethod
    def is_leap(y):
        return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)

    def __repr__(self):
        return f"Date({self.d}, {self.m}, {self.y})"

print(Date.from_string("19-12-2026"), Date.is_leap(2028))
```

Output:

```text
Date(19, 12, 2026) True
```

## Magic (dunder) methods
Methods with double underscores let your objects work with Python's operators and built-ins.

| Method | Called by |
|---|---|
| `__init__` | `Class(...)` |
| `__str__` / `__repr__` | `print(obj)` / the console and lists |
| `__len__` | `len(obj)` |
| `__eq__`, `__lt__` | `==`, `<` (and so `sorted`) |
| `__add__` | `+` |
| `__getitem__` | `obj[i]` |
| `__contains__` | `x in obj` |
| `__iter__` | `for x in obj` |
| `__hash__` | dict keys and sets |
| `__call__` | `obj()` |

```python
class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    def __eq__(self, other):
        return (self.x, self.y) == (other.x, other.y)
    def __lt__(self, other):
        return (self.x ** 2 + self.y ** 2) < (other.x ** 2 + other.y ** 2)
    def __hash__(self):
        return hash((self.x, self.y))
    def __len__(self):
        return 2
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

a, b = Vector(1, 2), Vector(3, 4)
print(a + b, a == Vector(1, 2), len(a))
print(sorted([b, a]), {a, Vector(1, 2)})
```

Output:

```text
Vector(4, 6) True 2
[Vector(1, 2), Vector(3, 4)] {Vector(1, 2)}
```

**If you define `__eq__`, define `__hash__` too**, or objects can't go into sets and dicts.

## dataclass: less boilerplate

```python
from dataclasses import dataclass, field

@dataclass(order=True)
class Employee:
    salary: int
    name: str = field(compare=False)

team = [Employee(50000, "Ravi"), Employee(42000, "Anu")]
print(sorted(team)[0], Employee(1, "x") == Employee(1, "y"))
```

Output:

```text
Employee(salary=42000, name='Anu') True
```

`@dataclass` writes `__init__`, `__repr__` and `__eq__` for you (and `__lt__` etc. with `order=True`).

## Composition: "has-a" instead of "is-a"

```python
class Engine:
    def start(self):
        return "engine started"

class Car:
    def __init__(self):
        self.engine = Engine()          # a Car HAS an Engine

    def drive(self):
        return self.engine.start() + ", driving"

print(Car().drive())
```

Output:

```text
engine started, driving
```

Prefer composition when the relationship is "has-a"; use inheritance only for a true "is-a".

## Mini project: a library system

```python
class Book:
    def __init__(self, isbn, title):
        self.isbn, self.title, self.available = isbn, title, True

class Member:
    LIMIT = 2
    def __init__(self, name):
        self.name, self.books = name, []

class Library:
    def __init__(self):
        self.books = {}

    def add(self, book):
        self.books[book.isbn] = book

    def issue(self, isbn, member):
        book = self.books.get(isbn)
        if book is None:
            return "no such book"
        if not book.available:
            return f"{book.title} is already issued"
        if len(member.books) >= Member.LIMIT:
            return f"{member.name} has reached the limit"
        book.available = False
        member.books.append(book)
        return f"{book.title} issued to {member.name}"

    def give_back(self, isbn, member):
        book = self.books[isbn]
        member.books.remove(book)
        book.available = True
        return f"{book.title} returned"

lib = Library()
for i, t in [(1, "Python 101"), (2, "DSA"), (3, "Networks")]:
    lib.add(Book(i, t))
gk, anu = Member("GK"), Member("Anu")
print(lib.issue(1, gk))
print(lib.issue(1, anu))
print(lib.issue(2, gk))
print(lib.issue(3, gk))
print(lib.give_back(1, gk))
print(lib.issue(1, anu))
```

Output:

```text
Python 101 issued to GK
Python 101 is already issued
DSA issued to GK
GK has reached the limit
Python 101 returned
Python 101 issued to Anu
```

More design practice: [Design patterns](../../06_lld_design_patterns/README.md) and the [parking lot](../../02_lld_parking_lot/README.md) (in Java, but the design is the same).
