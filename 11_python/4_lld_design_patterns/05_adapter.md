# 05 – Adapter Pattern

**Family:** Structural · **Practice:** [NeetCode – Adapter](https://neetcode.io/problems/adapter/question)

## Real-world scenarios
> **In short:** use an Adapter when you must use a class whose **interface doesn't match** what your code expects, and you can't (or shouldn't) change either side.

1. **Payment gateways.** Your checkout calls `pay(amount_in_rupees)`; the new gateway's SDK wants `make_payment(paise, currency)`.
2. **Old (legacy) code.** A 10-year-old module returns XML; the new code wants dicts.
3. **Third-party libraries.** Switch from one SMS provider to another without touching the order code.
4. **Units.** A sensor gives Fahrenheit; your app works in Celsius.

**Real life:** a travel plug adapter. The socket and the plug don't change; the adapter sits between them.

## 1. The problem

```python
class RazorpaySDK:                          # third-party: we can't edit it
    def make_payment(self, paise, currency):
        return f"Razorpay charged {paise} paise in {currency}"

def checkout(gateway, amount):
    return gateway.pay(amount)              # our code expects pay(rupees)

try:
    checkout(RazorpaySDK(), 499)
except AttributeError as e:
    print("AttributeError:", e)
```

Output:

```text
AttributeError: 'RazorpaySDK' object has no attribute 'pay'
```

## 2. The idea
> **Adapter:** a class that has the interface the client expects (**target**) and, inside, calls the class that does the work (**adaptee**), converting the call.

```mermaid
classDiagram
    class PaymentGateway {
        <<abstract>>
        +pay(rupees) str
    }
    class RazorpayAdapter {
        -sdk RazorpaySDK
        +pay(rupees) str
    }
    class RazorpaySDK {
        +make_payment(paise, currency) str
    }
    PaymentGateway <|-- RazorpayAdapter
    RazorpayAdapter o-- RazorpaySDK : adaptee
    class Checkout
    Checkout --> PaymentGateway : uses
```

## 3. Classic code: object adapter (composition)

```python
from abc import ABC, abstractmethod

class PaymentGateway(ABC):                  # target: what our code wants
    @abstractmethod
    def pay(self, rupees): ...

class PaytmGateway(PaymentGateway):         # already fits
    def pay(self, rupees):
        return f"Paytm charged Rs.{rupees}"

class RazorpaySDK:                          # adaptee: doesn't fit
    def make_payment(self, paise, currency):
        return f"Razorpay charged {paise} paise in {currency}"

class RazorpayAdapter(PaymentGateway):      # adapter
    def __init__(self, sdk):
        self.sdk = sdk
    def pay(self, rupees):
        return self.sdk.make_payment(rupees * 100, "INR")   # convert the call

def checkout(gateway, amount):
    return gateway.pay(amount)

for g in [PaytmGateway(), RazorpayAdapter(RazorpaySDK())]:
    print(checkout(g, 499))
```

Output:

```text
Paytm charged Rs.499
Razorpay charged 49900 paise in INR
```

**Class adapter** (inherit from the adaptee instead of holding it) is also possible in Python with multiple inheritance, `class RazorpayAdapter(PaymentGateway, RazorpaySDK)`, but composition is preferred: it is looser and can adapt any subclass of the SDK.

## 4. The Pythonic way: duck typing and small wrappers
Python doesn't need a declared interface; the object just needs the right method. An adapter can be a tiny class, or even a function:

```python
class FahrenheitSensor:                     # gives Fahrenheit
    def read_f(self):
        return 98.6

class CelsiusAdapter:
    def __init__(self, sensor):
        self.sensor = sensor
    def read(self):                         # our app calls read() and wants Celsius
        return round((self.sensor.read_f() - 32) * 5 / 9, 1)

def show(sensor):
    print("Temperature:", sensor.read(), "C")

show(CelsiusAdapter(FahrenheitSensor()))

# adapting data: old code returns a tuple, new code wants a dict
def old_get_student():
    return (7, "Asha", "CSE")

def get_student():                          # an adapter function
    sid, name, course = old_get_student()
    return {"id": sid, "name": name, "course": course}

print(get_student())
```

Output:

```text
Temperature: 37.0 C
{'id': 7, 'name': 'Asha', 'course': 'CSE'}
```

## 5. When to use it

| Pros | Cons |
|---|---|
| Reuse classes you can't change | One more layer to read through |
| The client stays the same (Open/Closed) | Many adapters can hide a messy design |
| Swap providers by swapping adapters | |

**In Python itself:** `io.TextIOWrapper` adapts a byte stream into a text stream; `csv.DictReader` adapts rows into dicts; `functools.cmp_to_key` adapts an old compare function into a `key` function.

```python
from functools import cmp_to_key

def by_length_then_alpha(a, b):          # an old-style compare function: negative, 0 or positive
    return (len(a) - len(b)) or (a > b) - (a < b)

print(sorted(["pear", "fig", "apple", "kiwi"], key=cmp_to_key(by_length_then_alpha)))
```

Output:

```text
['fig', 'kiwi', 'pear', 'apple']
```

## 6. Interview questions
1. **Adapter vs Facade?** Adapter makes **one** class fit an **existing** interface; Facade gives a **new, simpler** interface to **many** classes.
2. **Adapter vs Decorator?** Adapter **changes** the interface; Decorator **keeps** it and adds behaviour.
3. **Object adapter vs class adapter?** Composition (holds the adaptee) vs inheritance (extends the adaptee). Prefer composition.
4. **Does Python need adapters, with duck typing?** Yes, when the **method names or data shapes** differ; duck typing only helps when they already match.

## 7. Try yourself
1. Write `StripeAdapter` for a fake `StripeSDK.charge(cents, "usd")`, and make `checkout` work with it.
2. Adapt a list of `(name, marks)` tuples so code that expects objects with `.name` and `.marks` works (hint: `namedtuple`).
