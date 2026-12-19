# 08 – Strategy Pattern

**Family:** Behavioural · **Practice:** [NeetCode – Strategy](https://neetcode.io/problems/strategy/question)

## Real-world scenarios
> **In short:** use a Strategy when there are **several ways (algorithms) to do the same job** and you want to choose or swap them at run time without `if-elif` chains.

1. **Payment modes.** UPI, card, cash on delivery, wallet: the checkout just calls `pay()`.
2. **Pricing and discounts.** Festival sale, student discount, first order free delivery.
3. **Parking fees.** Hourly, flat day rate, weekend pricing.
4. **Sorting and routing.** Fastest route vs shortest route vs no tolls (Google Maps).

## 1. The problem

```python
def final_price(amount, offer):
    if offer == "none":
        return amount
    elif offer == "festival":
        return amount * 0.8
    elif offer == "student":
        return amount - 50
    # every new offer means editing this function

print(final_price(500, "festival"))
```

Output:

```text
400.0
```

## 2. The idea
> **Strategy:** put each algorithm in its own class (or function) behind a common interface. The **context** holds one strategy and calls it; you can swap it any time.

```mermaid
classDiagram
    class DiscountStrategy {
        <<abstract>>
        +apply(amount) float
    }
    class NoDiscount
    class FestivalDiscount
    class StudentDiscount
    DiscountStrategy <|-- NoDiscount
    DiscountStrategy <|-- FestivalDiscount
    DiscountStrategy <|-- StudentDiscount
    class Cart {
        -strategy DiscountStrategy
        +set_strategy(s)
        +total() float
    }
    Cart o-- DiscountStrategy
```

## 3. Classic code

```python
from abc import ABC, abstractmethod

class DiscountStrategy(ABC):
    @abstractmethod
    def apply(self, amount): ...

class NoDiscount(DiscountStrategy):
    def apply(self, amount): return amount

class FestivalDiscount(DiscountStrategy):
    def __init__(self, percent):
        self.percent = percent
    def apply(self, amount): return amount * (100 - self.percent) / 100

class StudentDiscount(DiscountStrategy):
    def apply(self, amount): return max(0, amount - 50)

class Cart:
    def __init__(self, strategy=None):
        self.items = []
        self.strategy = strategy or NoDiscount()
    def add(self, name, price):
        self.items.append((name, price))
    def set_strategy(self, strategy):      # swap at run time
        self.strategy = strategy
    def total(self):
        return self.strategy.apply(sum(p for _, p in self.items))

cart = Cart()
cart.add("book", 300)
cart.add("pen", 200)
for s in [NoDiscount(), FestivalDiscount(20), StudentDiscount()]:
    cart.set_strategy(s)
    print(f"{type(s).__name__:17} -> Rs.{cart.total():.0f}")
```

Output:

```text
NoDiscount        -> Rs.500
FestivalDiscount  -> Rs.400
StudentDiscount   -> Rs.450
```

## 4. The Pythonic way: functions are strategies
In Python a strategy with one method is often just a **function**. Store them in a dict, pass them as arguments.

```python
def upi(amount): return f"Paid Rs.{amount} by UPI"
def card(amount): return f"Paid Rs.{amount + amount * 2 // 100} by card (2% fee)"
def cod(amount): return f"Pay Rs.{amount + 20} on delivery (Rs.20 COD charge)"

PAYMENTS = {"upi": upi, "card": card, "cod": cod}

def checkout(amount, mode):
    return PAYMENTS[mode](amount)

for mode in ["upi", "card", "cod"]:
    print(checkout(500, mode))

students = [("Asha", 91, 20), ("Ravi", 85, 19), ("Kavi", 91, 18)]
by_marks = lambda s: (-s[1], s[0])            # the sort strategy
by_age = lambda s: s[2]
print([s[0] for s in sorted(students, key=by_marks)])
print([s[0] for s in sorted(students, key=by_age)])
```

Output:

```text
Paid Rs.500 by UPI
Paid Rs.510 by card (2% fee)
Pay Rs.520 on delivery (Rs.20 COD charge)
['Asha', 'Kavi', 'Ravi']
['Kavi', 'Ravi', 'Asha']
```

`sorted(key=...)` **is** the Strategy pattern: the sorting algorithm stays the same, and you pass in the part that changes.

## 5. When to use it

| Pros | Cons |
|---|---|
| No `if-elif` chain; add a strategy without editing old code (Open/Closed) | More classes (or functions) to know about |
| Swap behaviour at run time | The client must know which strategy to pick |
| Each algorithm can be tested alone | Overkill for two fixed choices |

**In Python itself:** `key=` in `sorted`, `min`, `max`; `json.dumps(default=...)`; `threading.Thread(target=...)`; `logging` formatters and handlers.

## 6. Interview questions
1. **Strategy vs State?** Strategy: the **client** picks the algorithm and strategies don't know each other. State: the **object changes its own state**, and states decide the next state.
2. **Strategy vs Factory?** Factory decides **which object to create**; Strategy decides **which behaviour to run**. They are often used together: a factory returns the right strategy.
3. **How is it done in Python?** With classes behind an `ABC`, or simply with functions (first-class functions).
4. **Which SOLID principle?** Open/Closed and Dependency Inversion (the cart depends on `DiscountStrategy`, not on a concrete discount).

## 7. Try yourself
1. Add a `BuyOneGetOne` strategy that halves the price of every second item.
2. Write parking fee strategies: `hourly`, `flat_day` and `weekend`, and choose one from a dict.
