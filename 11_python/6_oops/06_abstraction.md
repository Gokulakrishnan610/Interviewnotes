# 06 – Abstraction: Abstract Classes and Interfaces

**Abstraction** = show **what** it does and hide **how**. When you drive, you use the brake pedal without knowing the parts behind it.

## 1. The problem

```python
class Payment:
    def pay(self, amount):
        pass                       # every child should write this

class Upi(Payment):
    def payy(self, amount):        # spelling mistake!
        print("Paid by UPI", amount)

p = Upi()
p.pay(500)                         # nothing happens, and no error
print("done")
```

Output:

```text
done
```

The mistake is silent. We want Python to **force** every child to write `pay`.

## 2. Abstract class with `ABC`

`ABC` means **Abstract Base Class**. Three steps:

1. `from abc import ABC, abstractmethod`
2. Make the parent inherit from `ABC`.
3. Write `@abstractmethod` above every method the children must write.

```python
from abc import ABC, abstractmethod

class Payment(ABC):
    def __init__(self, amount):          # yes, it can have __init__
        self.amount = amount

    @abstractmethod
    def pay(self):                       # every child must write this
        pass

    def receipt(self):                   # a normal method, shared by all children
        print("Receipt:", self.amount)

class Upi(Payment):
    def pay(self):
        print("Paid by UPI")

p = Upi(250)
p.pay()
p.receipt()
```

Output:

```text
Paid by UPI
Receipt: 250
```

### Python stops two mistakes

```python
from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self):
        pass

class Card(Payment):               # forgot to write pay()
    pass

try:
    Payment()
except TypeError:
    print("cannot create an object of an abstract class")

try:
    Card()
except TypeError:
    print("Card must write pay() first")
```

Output:

```text
cannot create an object of an abstract class
Card must write pay() first
```

## 3. Interface in Python

Python has no `interface` keyword. An abstract class with **only abstract methods** does the same job. A class can have several of them, because multiple inheritance is allowed.

```python
from abc import ABC, abstractmethod

class Flyable(ABC):
    @abstractmethod
    def fly(self):
        pass

class Swimmable(ABC):
    @abstractmethod
    def swim(self):
        pass

class Duck(Flyable, Swimmable):        # like "implements Flyable, Swimmable"
    def fly(self):
        print("duck flies")

    def swim(self):
        print("duck swims")

d = Duck()
d.fly()
d.swim()
print(isinstance(d, Flyable))
```

Output:

```text
duck flies
duck swims
True
```

## 4. The simpler way: `NotImplementedError`

You will also see this. It needs no import, but the mistake is found **only when the method is called**, not when the object is created.

```python
class Shape:
    def area(self):
        raise NotImplementedError("child must write area()")

class Square(Shape):
    pass

s = Square()                     # no error here
try:
    s.area()                     # the error comes here
except NotImplementedError as e:
    print(e)
```

Output:

```text
child must write area()
```

| | `ABC` + `@abstractmethod` | `NotImplementedError` |
|---|---|---|
| Error comes | When you create the object | When you call the method |
| Parent object allowed? | No | Yes |
| Better for | Real projects, interviews | Small programs |

## Java vs Python

| | Java | Python |
|---|---|---|
| Abstract class | `abstract class Payment` | `class Payment(ABC)` |
| Abstract method | `abstract void pay();` | `@abstractmethod` above `def pay(self)` |
| Interface | `interface Flyable` | An `ABC` with only abstract methods |
| Use it | `extends` one, `implements` many | `class Duck(Flyable, Swimmable)` |
| Missing method found | At compile time | When the object is created |
| Is it needed for polymorphism? | Yes | No, duck typing works without it |

## Abstract class vs interface

| | Abstract class | Interface style |
|---|---|---|
| Methods | Abstract and normal | Only abstract |
| Data in `__init__` | Yes | No |
| Use it when | Related classes **share code** | Different classes share an **ability** |
| Example | `Vehicle` → Car, Bike | `Flyable`, `Swimmable` |

## Solved problem: change the payment method without changing the shop

```python
from abc import ABC, abstractmethod

class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class Cash(PaymentMethod):
    def pay(self, amount):
        print("Cash", amount)
        return True

class Card(PaymentMethod):
    def __init__(self, limit):
        self.__limit = limit

    def pay(self, amount):
        if amount > self.__limit:
            print("Card declined")
            return False
        self.__limit -= amount
        print("Card", amount)
        return True

class Shop:
    def checkout(self, total, method):       # works with ANY payment method
        if method.pay(total):
            print("Order placed")
        else:
            print("Order failed")

shop = Shop()
shop.checkout(500, Cash())
shop.checkout(5000, Card(1000))
```

Output:

```text
Cash 500
Order placed
Card declined
Order failed
```

`Shop` knows only that `pay` exists, not how it works. This is **loose coupling**. You can add `Upi` tomorrow without touching `Shop`.

## Interview questions
1. **What is abstraction?** Showing what an object does and hiding how it does it.
2. **What is an abstract class in Python?** A class that inherits from `ABC` and has at least one `@abstractmethod`. You can't create its object.
3. **Does Python have interfaces?** Not as a keyword. Use an `ABC` with only abstract methods.
4. **What if a child doesn't write an abstract method?** Creating its object raises `TypeError`.
5. **Can an abstract class have `__init__` and normal methods?** Yes.
6. **Can an abstract method have a body?** Yes. The child must still write its own, and can call the parent's with `super()`.
7. **What if a class inherits from `ABC` but has no abstract methods?** You **can** create its object. In Java, an abstract class can never be created.
8. **Abstraction vs encapsulation?** Abstraction hides **how it works**. Encapsulation protects the **data**.

## Try yourself
Create an abstract class `Playable` with `play()`, write `Song` and `Video`, and play a mixed list.
