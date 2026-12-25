# 03 – Encapsulation: Public, `_protected`, `__private`

**Encapsulation** = keep the data and its methods together, and allow changes only through methods that check the rules.

**Real life:** you cannot touch the cash inside an ATM. You use its buttons, and it checks the rules.

## 1. The problem

```python
class Account:
    def __init__(self, balance):
        self.balance = balance

a = Account(500)
a.balance = -999            # nobody stops this
print(a.balance)
```

Output:

```text
-999
```

## 2. The three levels

Python has no `private` or `protected` keyword. It uses **underscores in the name**.

| Name | Meaning | Can outside code use it? |
|---|---|---|
| `balance` | **Public** | Yes |
| `_balance` | **Protected** (by agreement): for this class and its children | Yes, but you should not |
| `__balance` | **Private**: Python changes the name | Not with that name |

```python
class Account:
    def __init__(self, owner, balance):
        self.owner = owner              # public
        self._bank = "SBI"              # protected: please don't touch
        self.__balance = balance        # private

    def show(self):
        print(self.owner, self.__balance)      # inside the class it works

a = Account("Arun", 500)
a.show()
print(a.owner)
print(a._bank)                    # works, but it is bad manners
try:
    print(a.__balance)
except AttributeError as e:
    print("Error:", e)
```

Output:

```text
Arun 500
Arun
SBI
Error: 'Account' object has no attribute '__balance'
```

### Name mangling: how `__private` works

Python renames `__balance` to `_Account__balance` (`_ClassName__name`). So it is hidden, **not locked**.

```python
class Account:
    def __init__(self, balance):
        self.__balance = balance

a = Account(500)
print(a.__dict__)                 # what is really inside the object
print(a._Account__balance)        # possible, but never do this
a.__balance = -999                # creates a NEW attribute, the real one is safe
print(a._Account__balance)
```

Output:

```text
{'_Account__balance': 500}
500
500
```

## 3. Getter and setter methods

This is the same idea as in Java, and easy to explain.

```python
class Account:
    def __init__(self, balance):
        self.__balance = balance

    def get_balance(self):                  # getter: read
        return self.__balance

    def deposit(self, amount):              # change only after a check
        if amount <= 0:
            print("Invalid amount")
            return
        self.__balance += amount

a = Account(0)
a.deposit(500)
a.deposit(-100)
print(a.get_balance())
```

Output:

```text
Invalid amount
500
```

## 4. `@property`: the Python way

`@property` lets you write `s.marks` like a normal attribute, but Python runs your method behind it.

```python
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks              # uses the setter below, so it is checked too

    @property
    def marks(self):                    # runs on: s.marks
        return self.__marks

    @marks.setter
    def marks(self, value):             # runs on: s.marks = value
        if value < 0 or value > 100:
            print("Invalid marks:", value)
            self.__marks = 0
        else:
            self.__marks = value

s = Student("Arun", 80)
print(s.marks)                 # no brackets
s.marks = 95
print(s.marks)
s.marks = 500
print(s.marks)
```

Output:

```text
80
95
Invalid marks: 500
0
```

In real code, the setter usually raises an error instead of printing: `raise ValueError("Invalid marks")`. See [exceptions](08_exception_handling.md).

### Read-only: a property without a setter

```python
class Circle:
    def __init__(self, r):
        self.r = r

    @property
    def area(self):                    # calculated each time, can't be set
        return round(3.14 * self.r * self.r, 2)

c = Circle(2)
print(c.area)
c.r = 10
print(c.area)
try:
    c.area = 5
except AttributeError:
    print("area is read-only")
```

Output:

```text
12.56
314.0
area is read-only
```

## Java vs Python

| | Java | Python |
|---|---|---|
| Private | `private double balance;` | `self.__balance` |
| Protected | `protected` | `self._balance` (only an agreement) |
| Public | `public` | A normal name |
| Who enforces it? | The compiler | Mostly the programmer; `__` only renames |
| Reading a value | `a.getBalance()` | `a.balance` with `@property` |
| Constant | `final` | A name in CAPITALS (an agreement) |
| Style | Write getters from the start | Start public, add `@property` when you need a check |

**Python's idea:** "We are all adults here." It warns you, but it doesn't lock the door.

## Solved problem: an ATM with a PIN

```python
class ATM:
    def __init__(self, pin, balance):
        self.__pin = pin
        self.__balance = balance
        self.__wrong = 0

    def __check(self, pin):                 # a private method
        if self.__wrong == 3:
            print("Card blocked")
            return False
        if pin != self.__pin:
            self.__wrong += 1
            print("Wrong PIN")
            return False
        self.__wrong = 0
        return True

    def withdraw(self, pin, amount):
        if not self.__check(pin):
            return
        if amount > self.__balance:
            print("Not enough money")
            return
        self.__balance -= amount
        print("Take", amount, "- left", self.__balance)

atm = ATM(1234, 1000)
atm.withdraw(1234, 300)
atm.withdraw(1234, 5000)
atm.withdraw(1, 100)
atm.withdraw(2, 100)
atm.withdraw(3, 100)
atm.withdraw(1234, 100)        # the right PIN, but too late
```

Output:

```text
Take 300 - left 700
Not enough money
Wrong PIN
Wrong PIN
Wrong PIN
Card blocked
```

The outside code can't see the PIN, the balance or the wrong-PIN count. It can only press the "button" `withdraw`.

## Interview questions
1. **What is encapsulation?** Keeping data and its methods together, and letting outside code change the data only through checked methods.
2. **Is anything truly private in Python?** No. `__name` is renamed to `_ClassName__name`, which stops accidents, not a determined person.
3. **`_x` vs `__x`?** `_x` is only a message to programmers. `__x` is renamed by Python, so a child class can't overwrite it by accident.
4. **What is name mangling?** That renaming, `__x` → `_ClassName__x`.
5. **What is `@property`?** It lets a method be used like an attribute, so you can add checks without changing the code that uses it.
6. **`__x` vs `__x__`?** `__x` is private. `__x__` is a special method such as `__init__`, and it is not renamed.
7. **Encapsulation vs abstraction?** Encapsulation protects the **data**. Abstraction hides **how it works**.

## Try yourself
1. Write a `Temperature` class that refuses values below -273.15°C.
2. Write a `User` class where the password can be set and checked, but never read.
