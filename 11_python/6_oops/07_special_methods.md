# 07 – Special Methods: `__str__`, `__eq__`, `__hash__` and more

Methods with two underscores on both sides are called **special**, **magic** or **dunder** (double underscore) methods. You don't call them yourself. **Python calls them** when you use `print`, `==`, `len`, `+` and so on.

They do the job of Java's `toString`, `equals`, `hashCode` and `compareTo`, and more.

| Method | Python calls it on | Java |
|---|---|---|
| `__init__` | `Student("Arun")` | Constructor |
| `__str__` | `print(a)`, `str(a)` | `toString()` |
| `__repr__` | An object inside a list, or the console | `toString()` |
| `__eq__` | `a == b` | `equals()` |
| `__hash__` | Set items and dict keys | `hashCode()` |
| `__lt__` | `a < b`, `sorted(...)` | `compareTo()` |
| `__len__` | `len(a)` | `size()` |
| `__add__` | `a + b` | Not possible |
| `__getitem__` | `a[0]` | `get(0)` |
| `__contains__` | `x in a` | `contains(x)` |

## 1. `__str__` and `__repr__`: printing

Without them, `print(a)` shows something like `<__main__.Student object at 0x104b3d0>`.

```python
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def __str__(self):                       # for users
        return f"{self.name} got {self.marks}"

    def __repr__(self):                      # for programmers
        return f"Student('{self.name}', {self.marks})"

a = Student("Arun", 80)
print(a)                 # __str__
print([a])               # inside a list: __repr__
```

Output:

```text
Arun got 80
[Student('Arun', 80)]
```

If you write only one, write `__repr__`: `print` uses it when `__str__` is missing. Both must **return** a string, not print it.

## 2. `==` vs `is`, and `__eq__`

| | Asks |
|---|---|
| `a is b` | Is it the **same object**? |
| `a == b` | Do they have the **same content**? (if you wrote `__eq__`) |

```python
class NoEq:
    def __init__(self, id):
        self.id = id

class WithEq:
    def __init__(self, id):
        self.id = id

    def __eq__(self, other):
        if not isinstance(other, WithEq):
            return False
        return self.id == other.id

print(NoEq(1) == NoEq(1))            # default: same object only
print(WithEq(1) == WithEq(1))        # compares the id
print(WithEq(1) is WithEq(1))        # still two objects
print(WithEq(1) == "hello")
```

Output:

```text
False
True
False
False
```

## 3. `__hash__`: for sets and dict keys

A set first uses the **hash** to find the place, then `==` to compare. So:

1. If `a == b`, then `hash(a) == hash(b)` **must** be true.
2. If you write `__eq__`, write `__hash__` too. Otherwise Python doesn't allow the object in a set.

```python
class OnlyEq:
    def __init__(self, id):
        self.id = id
    def __eq__(self, other):
        return self.id == other.id

class Good:
    def __init__(self, id, name):
        self.id = id
        self.name = name
    def __eq__(self, other):
        return self.id == other.id and self.name == other.name
    def __hash__(self):
        return hash((self.id, self.name))      # hash of the same fields
    def __repr__(self):
        return f"{self.name}#{self.id}"

try:
    s = {OnlyEq(1)}
except TypeError as e:
    print(e)

s = set()
s.add(Good(1, "Arun"))
s.add(Good(1, "Arun"))           # refused: equal to the first
print(len(s), s)
```

Output:

```text
unhashable type: 'OnlyEq'
1 {Arun#1}
```

**Difference from Java:** if you forget `hashCode` in Java, you get silent duplicates. Python gives a clear error.

## 4. `__lt__`: sorting your objects

```python
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def __lt__(self, other):               # "less than" = comes first
        return self.marks > other.marks    # highest marks first

    def __repr__(self):
        return f"{self.name}:{self.marks}"

students = [Student("Priya", 85), Student("Arun", 70), Student("Divya", 92)]
students.sort()                            # uses __lt__
print(students)

students.sort(key=lambda s: s.name)        # another order: by name
print(students)
```

Output:

```text
[Divya:92, Priya:85, Arun:70]
[Arun:70, Divya:92, Priya:85]
```

`__lt__` is like `Comparable`. `key=` is like `Comparator`. In daily Python, `key=` is used much more.

## 5. A class that behaves like a list

```python
class Playlist:
    def __init__(self):
        self.songs = []

    def add(self, song):
        self.songs.append(song)

    def __len__(self):                  # len(p)
        return len(self.songs)

    def __getitem__(self, index):       # p[0], and also "for song in p"
        return self.songs[index]

    def __contains__(self, song):       # "x" in p
        return song in self.songs

p = Playlist()
p.add("Vaathi")
p.add("Arabic Kuthu")
print(len(p))
print(p[0])
print("Vaathi" in p)
for song in p:
    print("-", song)
```

Output:

```text
2
Vaathi
True
- Vaathi
- Arabic Kuthu
```

## 6. Shallow copy vs deep copy

| `b = a` | `copy.copy(a)` (shallow) | `copy.deepcopy(a)` (deep) |
|---|---|---|
| Same object, two names | New object, inner lists are **shared** | New object, inner lists are copied too |

```python
import copy

class Student:
    def __init__(self, name, skills):
        self.name = name
        self.skills = skills

a = Student("Arun", ["Python"])
shallow = copy.copy(a)
deep = copy.deepcopy(a)

a.skills.append("SQL")
print(shallow.skills)          # shared list: changed
print(deep.skills)             # own list: safe
```

Output:

```text
['Python', 'SQL']
['Python']
```

## 7. `@dataclass`: Python writes these for you

For a class that only holds data, `@dataclass` creates `__init__`, `__repr__` and `__eq__`. It is similar to a Java `record`. Learn the normal way first and use this later.

```python
from dataclasses import dataclass

@dataclass
class Student:
    name: str
    marks: int

a = Student("Arun", 80)
print(a)
print(a == Student("Arun", 80))
```

Output:

```text
Student(name='Arun', marks=80)
True
```

## Interview questions
1. **What are magic (dunder) methods?** Methods such as `__init__` and `__str__` that Python calls for you.
2. **`__str__` vs `__repr__`?** Readable text for users; exact text for programmers. `print` uses `__str__` first. A list uses `__repr__`.
3. **`==` vs `is`?** Same content vs same object.
4. **What if you write `__eq__` but not `__hash__`?** The object can't go into a set or be a dict key: `TypeError: unhashable type`.
5. **How do you sort a list of objects?** `sort(key=lambda s: s.marks)`, or write `__lt__`.
6. **Shallow vs deep copy?** Inner objects shared, or copied too.
7. **How does `for x in obj` work?** Python calls `__iter__`. If it is missing, it tries `__getitem__` with 0, 1, 2, ...
8. **What does `@dataclass` do?** Writes `__init__`, `__repr__` and `__eq__` from the fields.

## Try yourself
1. Create a `Point(x, y)` class that works correctly as a dict key.
2. Create a `Cart` class where `len(cart)` gives the number of items and `cart1 + cart2` joins two carts.
