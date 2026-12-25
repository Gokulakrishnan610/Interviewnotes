# 04 – OOP Interview Questions

The OOP basics with full programs are in the [OOP section](../6_oops/01_class_object_init_self.md). These are the questions interviewers ask.

**1. What is `self`?** The object the method was called on. `obj.method(5)` is really `Class.method(obj, 5)`. It is a convention, not a keyword, but always call it `self`.

**2. `__init__` vs `__new__`?**
- `__new__(cls)` **creates** the object (rarely written; used for singletons and immutable types).
- `__init__(self)` **initialises** the object that `__new__` made. It returns `None`.

```python
class Demo:
    def __new__(cls, *args):
        print("1. __new__ creates")
        return super().__new__(cls)

    def __init__(self, x):
        print("2. __init__ sets x =", x)
        self.x = x

d = Demo(5)
```

Output:

```text
1. __new__ creates
2. __init__ sets x = 5
```

**3. Class variable vs instance variable?** A class variable is shared by all objects; an instance variable belongs to one object. Assigning through `self` creates an instance variable that **hides** the class one.

```python
class Student:
    school = "RIT"                 # class variable
    def __init__(self, name):
        self.name = name           # instance variable

a, b = Student("A"), Student("B")
a.school = "Other"                 # creates a.school, hides the class one
print(a.school, b.school, Student.school)
Student.school = "REC"
print(a.school, b.school)
```

Output:

```text
Other RIT RIT
Other REC
```

**4. Instance method vs `@classmethod` vs `@staticmethod`?**

| | Gets | Use for |
|---|---|---|
| instance method | `self` (the object) | Works with object data |
| `@classmethod` | `cls` (the class) | Other constructors: `Date.from_string("2026-12-19")`; works with subclasses |
| `@staticmethod` | nothing | A helper that belongs to the class but needs neither |

```python
class Date:
    def __init__(self, y, m, d):
        self.y, self.m, self.d = y, m, d

    @classmethod
    def from_string(cls, s):
        return cls(*map(int, s.split("-")))

    @staticmethod
    def is_leap(y):
        return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)

d = Date.from_string("2024-02-29")
print(d.y, d.m, d.d, Date.is_leap(2024), Date.is_leap(1900))
```

Output:

```text
2024 2 29 True False
```

**5. How is encapsulation done without `private`?** By convention.
- `_name` means "internal, please don't touch".
- `__name` triggers **name mangling** to `_ClassName__name`, which hides it from subclasses and outsiders. It is not truly private.
- Use `@property` for controlled access.

```python
class Account:
    def __init__(self, balance):
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("negative balance")
        self.__balance = value

acc = Account(100)
acc.balance = 50
print(acc.balance, acc._Account__balance)
try:
    acc.balance = -5
except ValueError as e:
    print("ValueError:", e)
```

Output:

```text
50 50
ValueError: negative balance
```

**6. Does Python support multiple inheritance? What is MRO?** Yes. The **Method Resolution Order** is the order Python searches the classes for a method. It uses the **C3 linearisation** algorithm: children before parents, and the left parent before the right. See it with `Class.__mro__` or `Class.mro()`.

```python
class A:
    def hi(self): return "A"
class B(A):
    def hi(self): return "B"
class C(A):
    def hi(self): return "C"
class D(B, C):
    pass

print(D().hi(), [k.__name__ for k in D.__mro__])
```

Output:

```text
B ['D', 'B', 'C', 'A', 'object']
```

That is how Python solves the **diamond problem**: `A` appears only once, at the end.

**7. What does `super()` do?** It calls the **next class in the MRO**, not simply "the parent". In multiple inheritance, this makes every class's `__init__` run exactly once if all of them call `super().__init__()`.

**8. Is there method overloading?** Not by signature: a second `def` with the same name **replaces** the first. Use default arguments, `*args`, or `functools.singledispatch` instead. **Overriding** (a subclass redefining a method) works normally.

**9. What is polymorphism / duck typing in Python?** "If it walks like a duck and quacks like a duck, it's a duck." Python doesn't check the type; it only needs the object to **have** the method. Any object with `__len__` works with `len()`.

**10. What are dunder (magic) methods? Name some.**

| Method | Called by |
|---|---|
| `__init__` | `Class(...)` |
| `__str__` | `str(x)`, `print(x)`: friendly text |
| `__repr__` | `repr(x)`, the console, inside lists: developer text |
| `__len__` | `len(x)` |
| `__eq__`, `__lt__` | `==`, `<` (and so `sort`) |
| `__hash__` | `hash(x)`, dict keys, sets |
| `__add__` | `+` |
| `__getitem__` | `x[i]` |
| `__iter__`, `__next__` | `for` loops |
| `__contains__` | `in` |
| `__call__` | `x()` |
| `__enter__`, `__exit__` | `with x:` |

```python
class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y
    def __add__(self, o):
        return Vector(self.x + o.x, self.y + o.y)
    def __eq__(self, o):
        return (self.x, self.y) == (o.x, o.y)
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"
    def __len__(self):
        return 2

v = Vector(1, 2) + Vector(3, 4)
print(v, v == Vector(4, 6), len(v), [v])
```

Output:

```text
Vector(4, 6) True 2 [Vector(4, 6)]
```

**11. `__str__` vs `__repr__`?** `__str__` is for users (readable). `__repr__` is for developers (unambiguous, ideally valid code to rebuild the object). If only `__repr__` exists, `print` uses it.

**12. If I define `__eq__`, what happens to `__hash__`?** Python sets `__hash__` to `None`, so the objects become **unhashable** (can't go in sets or be dict keys) unless you also define `__hash__`. Equal objects must have equal hashes.

**13. What is an abstract class in Python?** Inherit from `abc.ABC` and mark methods with `@abstractmethod`. The class can't be instantiated until a subclass implements every abstract method.

```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self): ...

class Square(Shape):
    def __init__(self, s):
        self.s = s
    def area(self):
        return self.s * self.s

try:
    Shape()
except TypeError as e:
    print("TypeError:", e)
print(Square(3).area())
```

Output:

```text
TypeError: Can't instantiate abstract class Shape without an implementation for abstract method 'area'
9
```

**14. What is a dataclass?** `@dataclass` writes `__init__`, `__repr__` and `__eq__` for you from the type-annotated fields. `@dataclass(frozen=True)` makes it immutable and hashable; `order=True` adds `<`.

```python
from dataclasses import dataclass, field

@dataclass(order=True)
class Employee:
    salary: int
    name: str = field(compare=False)

staff = [Employee(50000, "Ravi"), Employee(30000, "Asha")]
print(min(staff), sorted(staff)[0].name)
```

Output:

```text
Employee(salary=30000, name='Asha') Asha
```

**15. What is `__slots__`?** `__slots__ = ("x", "y")` stops Python from making a per-object `__dict__`: objects use less memory and get slightly faster attribute access, but you can't add new attributes.

**16. How do you make a singleton?** Override `__new__` to always return the same instance, or simply use a **module** (modules are imported once).

```python
class Config:
    _instance = None
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

print(Config() is Config())
```

Output:

```text
True
```

**17. Composition vs inheritance?** Inheritance is **is-a** (`Dog` is an `Animal`). Composition is **has-a** (`Car` has an `Engine`). Prefer composition when the relationship isn't truly is-a; it is more flexible.

**18. What is a metaclass?** The "class of a class": classes are objects made by `type`. A metaclass customises class creation (used by frameworks such as Django ORM). Rarely needed: "if you wonder whether you need one, you don't".

**19. `isinstance` vs `type(x) ==`?** `isinstance(x, Animal)` is also `True` for subclasses; `type(x) == Animal` is not. Prefer `isinstance`.

**20. Everything in Python inherits from what?** `object`. In Python 3 all classes are "new-style" and inherit from `object` automatically.
