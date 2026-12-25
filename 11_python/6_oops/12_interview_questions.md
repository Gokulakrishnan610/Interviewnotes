# 12 – Python OOP Interview Questions

## The four pillars in one line each

| Pillar | Meaning | Python words to mention |
|---|---|---|
| Encapsulation | Protect the data | `__private`, `@property` |
| Inheritance | Reuse a parent's code | `class Child(Parent)`, `super()`, MRO |
| Polymorphism | One call, many behaviours | Overriding, duck typing, `__add__` |
| Abstraction | Show what, hide how | `ABC`, `@abstractmethod` |

## Basics
1. **Class vs object?** Blueprint; a real thing made from it.
2. **What is `self`?** The object the method was called on.
3. **What is `__init__`?** The method that sets up a new object.
4. **`__init__` vs `__new__`?** `__new__` creates the object; `__init__` fills it.
5. **Instance vs class variable?** One per object; one shared copy.
6. **Instance vs class vs static method?** Gets `self`; gets `cls`; gets nothing.
7. **What does `del a` do?** Removes the **name** `a`. The object is removed when no name points to it.
8. **What is `__dict__`?** The dictionary where an object keeps its attributes.
9. **Can you add an attribute after creating the object?** Yes, `a.city = "Chennai"`, unless the class uses `__slots__`.

## The pillars
10. **How do you make data private?** Two underscores, `__x`. Python renames it to `_Class__x`.
11. **`_x` vs `__x` vs `__x__`?** An agreement; renamed; a special method.
12. **What is `@property`?** A method used like an attribute, with an optional setter that checks the value.
13. **What does `super()` do?** Calls the next class in the MRO.
14. **What is the MRO?** The search order for methods: the class, its parents from left to right, `object` last.
15. **Does Python support multiple inheritance?** Yes.
16. **Overloading in Python?** Not supported. Use default values or `*args`.
17. **What is duck typing?** Only the methods matter, not the type.
18. **How do you make an abstract class?** Inherit from `ABC` and use `@abstractmethod`.
19. **Does Python have interfaces?** Not as a keyword. Use an `ABC` with only abstract methods.
20. **Composition vs inheritance?** has-a vs is-a. Prefer composition.

## Special methods
21. **`__str__` vs `__repr__`?** For users; for programmers.
22. **`==` vs `is`?** Content; same object.
23. **Why write `__hash__` with `__eq__`?** Otherwise the object can't go into a set or be a dict key.
24. **How do you sort objects?** `key=lambda s: s.marks`, or `__lt__`.
25. **Shallow vs deep copy?** Inner objects shared; copied.

Longer answers with code are in the [OOP questions page](../3_python_interview/04_oop_questions.md).

## Guess the output

Cover the output and try each one first.

### 1. Class variable

```python
class A:
    x = 10

a = A()
b = A()
a.x = 20
A.x = 30
print(a.x, b.x)
```

Output:

```text
20 30
```

`a` has its own `x`. `b` still uses the class.

### 2. Shared list

```python
class Team:
    members = []

    def add(self, name):
        self.members.append(name)

a = Team()
b = Team()
a.add("Arun")
b.add("Priya")
print(a.members)
```

Output:

```text
['Arun', 'Priya']
```

One list for the whole class.

### 3. Parent calls an overridden method

```python
class Parent:
    def __init__(self):
        self.show()

    def show(self):
        print("parent")

class Child(Parent):
    def show(self):
        print("child")

Child()
```

Output:

```text
child
```

`self` is a `Child` object, even inside the parent's code.

### 4. Private names in parent and child

```python
class Parent:
    def __init__(self):
        self.__x = 1

    def show(self):
        print(self.__x)

class Child(Parent):
    def __init__(self):
        super().__init__()
        self.__x = 2          # this is _Child__x, a different variable

Child().show()
```

Output:

```text
1
```

### 5. Which `hello`?

```python
class A:
    def hello(self):
        print("A")

class B(A):
    pass

class C(A):
    def hello(self):
        print("C")

class D(B, C):
    pass

D().hello()
```

Output:

```text
C
```

The order is D, B, **C**, A. `B` has no `hello`, and `C` comes before `A`.

### 6. Return inside finally

```python
def test():
    try:
        return 1
    finally:
        print("finally")

print(test())
```

Output:

```text
finally
1
```

### 7. Same object or same content?

```python
class P:
    def __init__(self, x):
        self.x = x

a = P(5)
b = P(5)
c = a
print(a == b, a == c, a.x == b.x)
```

Output:

```text
False True True
```

Without `__eq__`, `==` is true only for the same object.

## Coding questions they ask

| Question | Practise on |
|---|---|
| Write a bank account with deposit and withdraw | [Page 01](01_class_object_init_self.md) |
| Count how many objects were created | [Page 02](02_class_variables_and_methods.md) |
| Write an ATM with a PIN | [Page 03](03_encapsulation.md) |
| Calculate salaries of employees and managers | [Page 04](04_inheritance.md) |
| Total area of different shapes | [Page 05](05_polymorphism.md) |
| Payment system with cash, card and UPI | [Page 06](06_abstraction.md) |
| Sort student objects by marks | [Page 07](07_special_methods.md) |
| Your own exception for a low balance | [Page 08](08_exception_handling.md) |
| Library system | [Page 10](10_solid_and_mini_project.md) |
| Parking lot | [Project](../5_projects/2_lld_parking_lot/README.md) |

## How to answer an OOP question
1. **Definition** in one line.
2. **Real-life example**, such as the ATM for encapsulation.
3. **Small code example**, five lines are enough.
4. **Where you used it**: the parking lot (inheritance in `Vehicle`) or the student app (`StudentDAO` has one job).
