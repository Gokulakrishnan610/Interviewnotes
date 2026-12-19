# 01 – Factory Method Pattern

**Family:** Creational · **Practice:** [NeetCode – Factory](https://neetcode.io/problems/factory/question)

## Real-world scenarios
> **In short:** use a Factory when the code must create **one of several related classes**, the choice depends on input or config, and the caller shouldn't care which.

1. **Notifications (Swiggy, Zomato).** The user picks SMS, email or WhatsApp. `NotificationFactory.create(pref)` returns the right sender; the order code just calls `send()`.
2. **File parsers.** An upload accepts `.csv`, `.json` or `.xlsx`; `parser_for(filename)` returns the right parser.
3. **Payment gateways.** Indian users get Razorpay, US users get Stripe.
4. **Games.** A level file says `"zombie"` or `"robot"`; a factory turns each word into an enemy object.

**Signs you need it:** the same `if type == ...: X() elif ...: Y()` appears in several places, or new types will keep coming.

## 1. The problem

```python
type_ = "car"
if type_ == "car":
    v = "Car()"
elif type_ == "bike":
    v = "Bike()"
print(v)
```

Output:

```text
Car()
```

- This `if-elif` is copied everywhere a vehicle is created.
- Adding `Truck` means editing every copy.
- Every caller depends on every concrete class.

## 2. The idea
> **Factory Method:** one method creates the object and decides **which class**; the caller only knows the common interface.

```mermaid
classDiagram
    class Vehicle {
        <<abstract>>
        +drive() str
        +wheels() int
    }
    class Car
    class Bike
    class Truck
    Vehicle <|-- Car
    Vehicle <|-- Bike
    Vehicle <|-- Truck
    class VehicleFactory {
        +create(kind)$ Vehicle
    }
    VehicleFactory ..> Vehicle : creates
```

| Name | What it is |
|---|---|
| **Simple Factory** | One function or static method with the choice inside. The most asked. |
| **Factory Method** (GoF) | An abstract creator with a `create_vehicle()` method; each **subclass** decides the product. |
| **Abstract Factory** | Creates a **family** of matching objects (a dark button **and** a dark checkbox). |

## 3. Classic code: Simple Factory and Factory Method

```python
from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def drive(self): ...
    @abstractmethod
    def wheels(self): ...

class Car(Vehicle):
    def drive(self): return "Driving a car"
    def wheels(self): return 4

class Bike(Vehicle):
    def drive(self): return "Riding a bike"
    def wheels(self): return 2

class Truck(Vehicle):
    def drive(self): return "Driving a truck"
    def wheels(self): return 6

class VehicleFactory:                       # Simple Factory
    @staticmethod
    def create(kind):
        if kind == "car":
            return Car()
        if kind == "bike":
            return Bike()
        if kind == "truck":
            return Truck()
        raise ValueError("Unknown vehicle: " + kind)

for kind in ["car", "bike", "truck"]:
    v = VehicleFactory.create(kind)        # the caller never writes Car()
    print(v.drive(), "with", v.wheels(), "wheels")
try:
    VehicleFactory.create("plane")
except ValueError as e:
    print(e)

class Delivery(ABC):                        # Factory Method (GoF)
    @abstractmethod
    def create_vehicle(self): ...           # the factory method

    def deliver(self):                      # shared code that USES the product
        return "Delivered: " + self.create_vehicle().drive()

class CarDelivery(Delivery):
    def create_vehicle(self): return Car()

class BikeDelivery(Delivery):
    def create_vehicle(self): return Bike()

for d in [CarDelivery(), BikeDelivery()]:
    print(d.deliver())
```

Output:

```text
Driving a car with 4 wheels
Riding a bike with 2 wheels
Driving a truck with 6 wheels
Unknown vehicle: plane
Delivered: Driving a car
Delivered: Riding a bike
```

## 4. The Pythonic way: a dict of classes
Classes are objects, so store them in a dict. Adding a type is **one line** (or one decorator), with no `if-elif`.

```python
REGISTRY = {}

def register(name):                    # a decorator that adds the class to the registry
    def wrap(cls):
        REGISTRY[name] = cls
        return cls
    return wrap

@register("sms")
class Sms:
    def send(self, msg): return "SMS: " + msg

@register("email")
class Email:
    def send(self, msg): return "Email: " + msg

@register("whatsapp")
class WhatsApp:
    def send(self, msg): return "WhatsApp: " + msg

def create(kind):
    try:
        return REGISTRY[kind]()
    except KeyError:
        raise ValueError(f"no sender called {kind!r}") from None

for pref in ["sms", "whatsapp", "email"]:
    print(create(pref).send("Order #42 is on the way"))
print(sorted(REGISTRY))
```

Output:

```text
SMS: Order #42 is on the way
WhatsApp: Order #42 is on the way
Email: Order #42 is on the way
['email', 'sms', 'whatsapp']
```

## 5. Abstract Factory (a family of matching objects)

```python
class LightButton:
    def draw(self): return "white button"
class LightCheckbox:
    def draw(self): return "white checkbox"
class DarkButton:
    def draw(self): return "black button"
class DarkCheckbox:
    def draw(self): return "black checkbox"

class LightUI:
    def button(self): return LightButton()
    def checkbox(self): return LightCheckbox()

class DarkUI:
    def button(self): return DarkButton()
    def checkbox(self): return DarkCheckbox()

def render(ui):                            # works with any family, never mixes them
    return ui.button().draw() + " + " + ui.checkbox().draw()

print(render(LightUI()))
print(render(DarkUI()))
```

Output:

```text
white button + white checkbox
black button + black checkbox
```

## 6. When to use it

| Pros | Cons |
|---|---|
| Creation code is in one place | More classes |
| Caller depends only on the interface | Overkill when there is only one type |
| New types need no change to callers (Open/Closed) | |

**In Python itself:** `open()` returns a `TextIOWrapper` or `BufferedReader` depending on the mode; `datetime.fromisoformat()`, `dict.fromkeys()` and `int.from_bytes()` are factory **class methods**; `logging.getLogger(name)`.

## 7. Interview questions
1. **Simple Factory vs Factory Method?** One function with the choice inside vs subclasses that override a creation method (no `if` at all).
2. **Factory Method vs Abstract Factory?** One product vs a family of matching products.
3. **How is it different in Python?** Classes are first-class objects, so a dict `{"car": Car}` (a registry) replaces the `switch`. `@classmethod` constructors such as `Date.from_string()` are also factories.
4. **Which SOLID principles?** Open/Closed and Dependency Inversion.

## 8. Try yourself
1. Add `Truck` to the Factory Method version. Which classes changed?
2. Write `parser_for(filename)` that returns a `CsvParser` or `JsonParser` based on the extension, using a dict.
