# 01 – Class, Object, `__init__` and `self`

**OOP (Object-Oriented Programming)** puts data and the functions that use it together, inside objects.

| | Meaning | Real-life example |
|---|---|---|
| **Class** | A blueprint | House plan |
| **Object** | A real thing made from it | The actual house |
| **Attribute** | Data inside an object | The colour of the house |
| **Method** | A function inside a class | Opening the door |

You can build many houses from one plan. Each house has its own colour, and all of them can open their doors.

## 1. Why do we need a class?

Without a class, the data of one student is spread over separate variables:

```python
name1 = "Arun"
marks1 = 80
name2 = "Priya"
marks2 = 95
print(name1, marks1)
print(name2, marks2)
```

Output:

```text
Arun 80
Priya 95
```

For 100 students you would need 200 variables. With a class, you describe a student **once** and create as many as you need.

## 2. The smallest class

```python
class Student:
    pass                    # "pass" = nothing here yet

a = Student()               # create an object: no "new" in Python
a.name = "Arun"             # add an attribute from outside
print(a.name)
print(type(a).__name__)
```

Output:

```text
Arun
Student
```

This works, but you could forget to set `name` on one object. `__init__` fixes that.

## 3. `__init__`: the constructor

`__init__` runs **automatically** when you create an object. Use it to give every object its starting data.

```python
class Student:
    def __init__(self, name, marks):      # runs on Student("Arun", 80)
        self.name = name                  # self.name = the object's attribute, name = the parameter
        self.marks = marks

    def show(self):                       # a method
        print(self.name, self.marks)

a = Student("Arun", 80)
b = Student("Priya", 95)
a.show()
b.show()
```

Output:

```text
Arun 80
Priya 95
```

**What happens on `a = Student("Arun", 80)`:**

```text
Step 1   Python creates an empty object          { }
Step 2   Python calls __init__(object, "Arun", 80)
Step 3   self.name = name                        { name: "Arun" }
Step 4   self.marks = marks                      { name: "Arun", marks: 80 }
Step 5   a now points to that object
```

## 4. What is `self`?

**`self` is the object that the method was called on.** When you write `a.show()`, `self` is `a`. When you write `b.show()`, `self` is `b`.

Python really turns `a.show()` into `Student.show(a)`. That is why every method needs `self` as its first parameter, and why you never pass it yourself.

```python
class Student:
    def __init__(self, name):
        self.name = name

    def show(self):
        print("I am", self.name)

a = Student("Arun")
b = Student("Priya")
a.show()                 # self is a
b.show()                 # self is b
Student.show(a)          # exactly what a.show() does
```

Output:

```text
I am Arun
I am Priya
I am Arun
```

| You write | Python runs | `self` is |
|---|---|---|
| `a.show()` | `Student.show(a)` | `a` |
| `b.show()` | `Student.show(b)` | `b` |

### Mistake 1: forgetting `self` in the method

```python
class Student:
    def show():                    # wrong: no self
        print("hello")

a = Student()
try:
    a.show()
except TypeError as e:
    print(e)
```

Output:

```text
Student.show() takes 0 positional arguments but 1 was given
```

"1 was given" is the object itself. Python passed it, but the method had no place for it.

### Mistake 2: forgetting `self.` when saving data

```python
class Student:
    def __init__(self, name):
        name = name                # wrong: only a local variable, lost after __init__

a = Student("Arun")
try:
    print(a.name)
except AttributeError as e:
    print(e)
```

Output:

```text
'Student' object has no attribute 'name'
```

Correct: `self.name = name`.

### `name` vs `self.name`

| | `name` | `self.name` |
|---|---|---|
| What is it? | A local variable (parameter) | An attribute of the object |
| Lives until | The method ends | The object is gone |
| Used by other methods? | No | Yes |

## 5. Two names, one object

```python
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

a = Student("Arun", 80)
b = Student("Priya", 95)
c = a                       # NOT a copy: the same object with a second name
c.marks = 100
print(a.marks)              # changed through c
print(a is c)               # same object?
print(a is b)
```

Output:

```text
100
True
False
```

```text
 a ──────────┐
             ├──────►  Student { "Arun", 100 }
 c ──────────┘
 b ─────────────────►  Student { "Priya", 95 }
```

When no name points to an object any more, Python removes it from memory (**garbage collection**).

## 6. Different ways to create an object

Java can have several constructors. **Python has only one `__init__`**: if you write two, the second replaces the first. Use **default values** instead.

```python
class Box:
    def __init__(self, length=1, width=1):      # default values
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

a = Box()                 # both defaults
b = Box(4)                # width uses the default
c = Box(4, 5)
d = Box(width=7)          # by name
print(a.area(), b.area(), c.area(), d.area())
```

Output:

```text
1 4 20 7
```

### Trap: never use a list as a default value

The default list is created **once** and shared by every object.

```python
class Wrong:
    def __init__(self, items=[]):         # one list shared by all objects
        self.items = items

class Right:
    def __init__(self, items=None):
        if items is None:
            items = []                    # a new list for each object
        self.items = items

a = Wrong()
b = Wrong()
a.items.append("pen")
print(b.items)            # b was never touched!

c = Right()
d = Right()
c.items.append("pen")
print(d.items)
```

Output:

```text
['pen']
[]
```

## Java vs Python

| | Java | Python |
|---|---|---|
| Create an object | `new Student("Arun", 80)` | `Student("Arun", 80)` |
| Constructor | Same name as the class | `__init__` |
| Current object | `this` (given automatically) | `self` (first parameter, you write it) |
| Is it needed for fields? | `this.` is optional | `self.` is **always** needed |
| Declare fields first? | Yes, with types | No, `self.x = ...` creates them |
| Many constructors? | Yes (overloading) | No, use default values |
| One class per public file? | Yes | No, many classes in one file |

## Solved problem: bank account

```python
class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount

    def withdraw(self, amount):
        if amount <= 0 or amount > self.balance:
            return False
        self.balance -= amount
        return True

a = Account("Arun", 1000)
b = Account("Priya", 500)
a.deposit(200)
print(a.withdraw(5000))        # not enough money
print(a.withdraw(300))
print(a.owner, a.balance)
print(b.owner, b.balance)      # b did not change
```

Output:

```text
False
True
Arun 900
Priya 500
```

There is a problem: anyone can write `a.balance = -999`. [Encapsulation](03_encapsulation.md) fixes it.

## Interview questions
1. **What is a class and what is an object?** A class is a blueprint. An object is a real thing made from it, with its own data.
2. **What is `self`?** The object the method was called on. `a.show()` is the same as `Student.show(a)`.
3. **Is `self` a keyword?** No, it is only a name everyone agrees on. Another name works, but always use `self`.
4. **What is `__init__`?** The method that runs automatically to set up a new object. It must return `None`.
5. **Does `__init__` create the object?** No. `__new__` creates it, and `__init__` fills it with data. In everyday talk, `__init__` is called the constructor.
6. **Can a class have two `__init__` methods?** No, the last one wins. Use default values or a [class method](02_class_variables_and_methods.md).
7. **What does `c = a` do with objects?** It gives the same object a second name. No copy is made.
8. **What happens without `__init__`?** The class still works. Objects start with no attributes of their own.

## Try yourself
1. Write a `Rectangle` class with `area()` and `perimeter()`.
2. Write a `Mobile` class with `brand` and `battery`, and methods `use(hours)` and `charge()`. The battery must stay between 0 and 100.
