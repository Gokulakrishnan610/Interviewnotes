# 02 – Class Variables, `@classmethod` and `@staticmethod`

In Java, `static` means "belongs to the class, not to one object". Python has no `static` keyword, but it has the same ideas.

## 1. Instance variable vs class variable

```python
class Student:
    college = "REC"                 # class variable: ONE copy, shared by all

    def __init__(self, name):
        self.name = name            # instance variable: each object has its own

a = Student("Arun")
b = Student("Priya")
print(a.name, a.college)
print(b.name, b.college)

Student.college = "Rajalakshmi"     # change it through the class
print(a.college, b.college)         # both see the change
```

Output:

```text
Arun REC
Priya REC
Rajalakshmi Rajalakshmi
```

```text
            Student (class)
            college = "Rajalakshmi"
              ▲             ▲
              │             │      "not in me? look in my class"
   a { name: "Arun" }   b { name: "Priya" }
```

**How Python finds `a.college`:** first inside the object `a`, then in its class, then in the parent classes.

| | Instance variable | Class variable |
|---|---|---|
| Written | Inside `__init__`, with `self.` | Inside the class, outside the methods |
| Copies | One for each object | One for the whole class |
| Use it for | Name, marks, balance | College name, tax rate, a counter |
| Change it with | `a.name = ...` | `Student.college = ...` |

### Trap: changing a class variable through an object

```python
class Student:
    college = "REC"

a = Student()
b = Student()
a.college = "MIT"            # makes a NEW variable inside a only
print(a.college)
print(b.college)
print(Student.college)
```

Output:

```text
MIT
REC
REC
```

`a.college = "MIT"` did not change the class. It created an instance variable in `a` that **hides** the class variable. To change it for everyone, write `Student.college = "MIT"`.

### Trap: a list as a class variable

```python
class Student:
    skills = []                       # shared by all!

    def add_skill(self, skill):
        self.skills.append(skill)     # changes the one shared list

a = Student()
b = Student()
a.add_skill("Python")
print(b.skills)
```

Output:

```text
['Python']
```

Fix: put `self.skills = []` in `__init__`.

## 2. Counting objects

A class variable is perfect for counting.

```python
class Counter:
    total = 0                        # shared

    def __init__(self):
        Counter.total += 1           # use the class name here
        self.id = Counter.total      # own number

a = Counter()
b = Counter()
c = Counter()
print(a.id, b.id, c.id)
print("total", Counter.total)
```

Output:

```text
1 2 3
total 3
```

## 3. The three kinds of methods

| | First parameter | Can use | Called with | Use it for |
|---|---|---|---|---|
| **Instance method** | `self` | The object and the class | `a.show()` | Almost everything |
| **`@classmethod`** | `cls` (the class) | Only the class | `Student.change_college(...)` | Class data, a second way to create objects |
| **`@staticmethod`** | Nothing | Only its own parameters | `Student.is_pass(60)` | A small helper that belongs here |

`@classmethod` and `@staticmethod` are **decorators**: labels written above a function that change how it behaves.

```python
class Student:
    college = "REC"

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def show(self):                          # instance method: needs one student
        print(self.name, self.marks, self.college)

    @classmethod
    def change_college(cls, new_name):       # class method: works on the class
        cls.college = new_name

    @staticmethod
    def is_pass(marks):                      # static method: needs neither
        return marks >= 50

a = Student("Arun", 80)
a.show()
Student.change_college("Rajalakshmi")
a.show()
print(Student.is_pass(35))
print(Student.is_pass(a.marks))
```

Output:

```text
Arun 80 REC
Arun 80 Rajalakshmi
False
True
```

**How to choose:**
- Does it use `self.something`? → **instance method**
- Does it use only class variables, or create an object? → **class method**
- Does it use neither? → **static method**

## 4. A class method as a second constructor

Python allows only one `__init__`. A class method gives you another way to build an object. This is its most common use.

```python
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    @classmethod
    def from_text(cls, text):                # "Arun-80" -> Student
        parts = text.split("-")
        return cls(parts[0], int(parts[1]))  # cls(...) is the same as Student(...)

a = Student("Priya", 95)
b = Student.from_text("Arun-80")
print(a.name, a.marks)
print(b.name, b.marks)
```

Output:

```text
Priya 95
Arun 80
```

## Java vs Python

| | Java | Python |
|---|---|---|
| Shared variable | `static int total;` | `total = 0` inside the class |
| Static method | `static boolean isPass(int m)` | `@staticmethod` |
| Method that gets the class | Doesn't exist | `@classmethod` with `cls` |
| Many constructors | Overloading | `@classmethod` such as `from_text` |
| Static block | `static { ... }` | Any code written directly in the class body runs once |
| `a.total = 5` on a shared variable | Changes the shared one | Creates a new one in `a` only |

## Solved problem: employees with automatic ids and a common bonus

```python
class Employee:
    next_id = 101
    bonus = 1000

    def __init__(self, name, salary):
        self.id = Employee.next_id
        Employee.next_id += 1
        self.name = name
        self.salary = salary

    def total(self):
        return self.salary + Employee.bonus

    @classmethod
    def set_bonus(cls, amount):
        cls.bonus = amount

a = Employee("Arun", 30000)
b = Employee("Priya", 50000)
print(a.id, a.name, a.total())
print(b.id, b.name, b.total())
Employee.set_bonus(5000)             # one change, all employees
print(a.total(), b.total())
```

Output:

```text
101 Arun 31000
102 Priya 51000
35000 55000
```

## Interview questions
1. **Class variable vs instance variable?** One shared copy in the class; one copy in each object.
2. **What happens with `a.college = "MIT"` if `college` is a class variable?** Python creates an instance variable in `a`. The class and the other objects don't change.
3. **`@classmethod` vs `@staticmethod`?** A class method gets the class as `cls`. A static method gets nothing.
4. **When do you use a class method?** To change class data, or as a second constructor such as `from_text`.
5. **Why use `cls(...)` instead of `Student(...)` there?** If a child class calls it, `cls` is the child, so the right type is created.
6. **Can you call a static method with an object?** Yes, `a.is_pass(60)` works, but the class name is clearer.
7. **Can a static method use `self`?** No. It doesn't receive the object.

## Try yourself
1. Write a `Book` class that counts how many books were created.
2. Write a `Temperature` class with a static method `to_fahrenheit(c)` and a class method `from_fahrenheit(f)` that creates an object in Celsius.
