# 10 – SOLID, Singleton and a Mini Project

## 1. SOLID: five rules for good design

| Letter | Rule | Simple meaning | Example |
|---|---|---|---|
| **S** | Single Responsibility | One class, one job | `Student` holds data, `StudentDAO` talks to the database |
| **O** | Open/Closed | Add new classes instead of editing old ones | Add `Upi`; `Shop` doesn't change |
| **L** | Liskov Substitution | A child must work wherever its parent works | `Penguin(Bird)` breaks if every `Bird` must `fly()` |
| **I** | Interface Segregation | Many small interfaces are better than one big one | `Flyable` and `Swimmable`, not one `AnimalActions` |
| **D** | Dependency Inversion | Depend on the abstract parent, not on one concrete class | `Shop` takes any `PaymentMethod` |

### S in code: before and after

```python
class ReportBad:                       # two jobs: calculating and saving
    def __init__(self, marks):
        self.marks = marks
    def average(self):
        return sum(self.marks) / len(self.marks)
    def save(self):
        print("saving to a file")

class Report:                          # job 1: calculate
    def __init__(self, marks):
        self.marks = marks
    def average(self):
        return sum(self.marks) / len(self.marks)

class ReportSaver:                     # job 2: save
    def save(self, report):
        print("saving average", report.average())

ReportSaver().save(Report([80, 90, 100]))
```

Output:

```text
saving average 90.0
```

Now a change in how we save doesn't touch the calculation.

## 2. Singleton: only one object of a class

Java uses a private constructor. Python can't hide the constructor, so we use a class method and always ask it for the object.

```python
class Config:
    __instance = None                     # the one object, shared by the class

    def __init__(self):
        print("created once")
        self.theme = "dark"

    @classmethod
    def get_instance(cls):
        if cls.__instance is None:
            cls.__instance = Config()
        return cls.__instance

a = Config.get_instance()
b = Config.get_instance()
print(a is b)
b.theme = "light"
print(a.theme)
```

Output:

```text
created once
True
light
```

Uses: settings, logging, a connection pool. More ways, including `__new__`, are on the [Singleton page](../4_lld_design_patterns/02_singleton.md).

## 3. Mini project: library
It uses all four pillars. Find each one while you read.

```python
from abc import ABC, abstractmethod

class Item(ABC):                              # abstraction: shared base
    def __init__(self, id, title):
        self.id = id
        self.title = title
        self.__borrowed = False               # encapsulation

    @abstractmethod
    def max_days(self):                       # every child must answer this
        pass

    def is_borrowed(self):
        return self.__borrowed

    def set_borrowed(self, value):
        self.__borrowed = value

    def fine(self, days_kept):
        late = days_kept - self.max_days()    # polymorphism: each item has its own limit
        if late > 0:
            return late * 2
        return 0

class Book(Item):                             # inheritance
    def max_days(self):
        return 14

class Magazine(Item):
    def max_days(self):
        return 7

class Library:
    def __init__(self):
        self.items = {}                       # id -> item

    def add(self, item):
        self.items[item.id] = item

    def borrow(self, id):
        if id not in self.items:
            print("No such item")
            return
        item = self.items[id]
        if item.is_borrowed():
            print(item.title, "is already taken")
            return
        item.set_borrowed(True)
        print("Borrowed", item.title, "for", item.max_days(), "days")

    def give_back(self, id, days_kept):
        if id not in self.items or not self.items[id].is_borrowed():
            print("Not borrowed")
            return
        item = self.items[id]
        item.set_borrowed(False)
        print("Returned", item.title + ", fine", item.fine(days_kept))

    def available(self):
        titles = []
        for item in self.items.values():
            if not item.is_borrowed():
                titles.append(item.title)
        return titles

lib = Library()
lib.add(Book(1, "Core Python"))
lib.add(Magazine(2, "Tech Weekly"))
lib.borrow(1)
lib.borrow(1)
lib.borrow(2)
print(lib.available())
lib.give_back(1, 10)
lib.give_back(2, 10)
lib.borrow(9)
```

Output:

```text
Borrowed Core Python for 14 days
Core Python is already taken
Borrowed Tech Weekly for 7 days
[]
Returned Core Python, fine 0
Returned Tech Weekly, fine 6
No such item
```

### Where is each pillar?

| Pillar | In this program |
|---|---|
| Encapsulation | `__borrowed` changes only through `set_borrowed` |
| Inheritance | `Book` and `Magazine` get `fine()` from `Item` |
| Polymorphism | `item.max_days()` gives 14 or 7, depending on the object |
| Abstraction | `Item` can't be created, and the user only calls `borrow` and `give_back` |
| Composition | `Library` **has** items |

## Interview questions
1. **What is SOLID?** Five design rules: one job per class, extend instead of edit, children must fit the parent, small interfaces, depend on abstractions.
2. **What is a singleton, and where is it used?** A class with one object: settings, logging, a connection pool.
3. **What is the simplest singleton in Python?** A module. Python loads it once, so its variables are shared.
4. **How do you find classes in a design question?** Nouns become classes, and verbs become methods.

## Try yourself
1. Add a `Dvd` that can be kept for 3 days. Which existing classes must change? *(None. That is the Open/Closed rule.)*
2. Record which member borrowed each item.
3. Read the [parking lot project](../5_projects/2_lld_parking_lot/README.md) and name the pillar behind each class.
