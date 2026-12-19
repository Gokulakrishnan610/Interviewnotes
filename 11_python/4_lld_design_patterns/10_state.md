# 10 – State Pattern

**Family:** Behavioural · **Practice:** [NeetCode – State](https://neetcode.io/problems/state/question)

## Real-world scenarios
> **In short:** use State when an object **behaves differently depending on its current state**, and `if state == ...` checks appear in every method.

1. **Vending machine.** Idle → has money → dispensing; "press button" means different things in each.
2. **Order lifecycle.** Placed → packed → shipped → delivered; cancel is allowed only before shipping.
3. **Traffic light.** Red → green → yellow → red.
4. **ATM, elevator, media player** (playing, paused, stopped).

## 1. The problem

```python
class Machine:
    def __init__(self):
        self.state = "idle"
    def insert_coin(self):
        if self.state == "idle":
            self.state = "has_coin"
            return "coin accepted"
        elif self.state == "has_coin":
            return "already has a coin"
        elif self.state == "sold_out":
            return "sold out, coin returned"
    # press(), refill() ... each repeats the same if-elif on state

print(Machine().insert_coin())
```

Output:

```text
coin accepted
```

Every method repeats the same `if-elif`, and adding a state means editing all of them.

## 2. The idea
> **State:** each state is its own class with the same methods. The object (the **context**) holds its current state object and passes every call to it. States decide the **next state**.

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> HasCoin : insert coin
    HasCoin --> Idle : press (stock left)
    HasCoin --> SoldOut : press (last item)
    HasCoin --> Idle : refund
    SoldOut --> Idle : refill
```

```mermaid
classDiagram
    class State {
        <<abstract>>
        +insert_coin(m) str
        +press(m) str
        +refund(m) str
    }
    class Idle
    class HasCoin
    class SoldOut
    State <|-- Idle
    State <|-- HasCoin
    State <|-- SoldOut
    class VendingMachine {
        -state State
        -stock int
        +insert_coin() str
        +press() str
    }
    VendingMachine o-- State
```

## 3. Code

```python
class State:
    def insert_coin(self, m): return "can't take a coin now"
    def press(self, m): return "insert a coin first"
    def refund(self, m): return "nothing to refund"
    def refill(self, m, n): return "machine isn't empty"

class Idle(State):
    def insert_coin(self, m):
        m.state = HasCoin()
        return "coin accepted"

class HasCoin(State):
    def insert_coin(self, m): return "already has a coin"
    def press(self, m):
        m.stock -= 1
        m.state = SoldOut() if m.stock == 0 else Idle()
        return f"here is your drink ({m.stock} left)"
    def refund(self, m):
        m.state = Idle()
        return "coin returned"

class SoldOut(State):
    def insert_coin(self, m): return "sold out, coin returned"
    def refill(self, m, n):
        m.stock = n
        m.state = Idle()
        return f"refilled with {n}"

class VendingMachine:
    def __init__(self, stock):
        self.stock = stock
        self.state = Idle()
    def insert_coin(self): return self.state.insert_coin(self)
    def press(self): return self.state.press(self)
    def refund(self): return self.state.refund(self)
    def refill(self, n): return self.state.refill(self, n)

m = VendingMachine(stock=2)
for action in ["press", "insert_coin", "insert_coin", "press", "insert_coin", "refund",
               "insert_coin", "press", "insert_coin", "refill", "insert_coin", "press"]:
    result = m.refill(5) if action == "refill" else getattr(m, action)()
    print(f"{action:12} [{type(m.state).__name__:8}] {result}")
```

Output:

```text
press        [Idle    ] insert a coin first
insert_coin  [HasCoin ] coin accepted
insert_coin  [HasCoin ] already has a coin
press        [Idle    ] here is your drink (1 left)
insert_coin  [HasCoin ] coin accepted
refund       [Idle    ] coin returned
insert_coin  [HasCoin ] coin accepted
press        [SoldOut ] here is your drink (0 left)
insert_coin  [SoldOut ] sold out, coin returned
refill       [Idle    ] refilled with 5
insert_coin  [HasCoin ] coin accepted
press        [Idle    ] here is your drink (4 left)
```

The base `State` class gives a default "not allowed" answer, so each state writes only the actions that mean something to it.

## 4. The Pythonic way: a transition table
For a simple machine without much behaviour per state, a **dict of transitions** is shorter:

```python
TRANSITIONS = {
    ("placed", "pack"): "packed",
    ("placed", "cancel"): "cancelled",
    ("packed", "ship"): "shipped",
    ("packed", "cancel"): "cancelled",
    ("shipped", "deliver"): "delivered",
}

status = "placed"
for event in ["ship", "pack", "ship", "cancel", "deliver"]:
    nxt = TRANSITIONS.get((status, event))
    if nxt is None:
        print(f"{event:8} not allowed while {status}")
    else:
        print(f"{event:8} {status} -> {nxt}")
        status = nxt
```

Output:

```text
ship     not allowed while placed
pack     placed -> packed
ship     packed -> shipped
cancel   not allowed while shipped
deliver  shipped -> delivered
```

Use classes when each state has **real behaviour**; use a table when states only control **which moves are allowed**.

## 5. When to use it

| Pros | Cons |
|---|---|
| No `if state ==` in every method | One class per state |
| Each state's rules are in one place | Overkill for 2 states with simple rules |
| Adding a state doesn't touch the others (mostly) | States know about each other (to pick the next one) |

## 6. Interview questions
1. **State vs Strategy?** Both hold an object behind an interface. In Strategy the **client** chooses and strategies are independent. In State the **states switch themselves**.
2. **Where are transitions decided?** Inside the state classes (as above) or in the context using a table. Inside the states is more flexible; a table is easier to see at a glance.
3. **What LLD questions use State?** Vending machine, ATM, elevator, order and payment status, traffic light, a document workflow (draft → review → published).

## 7. Try yourself
1. Add a `Maintenance` state that refuses everything except `finish_maintenance()`.
2. Model a traffic light with `next()` that goes red → green → yellow → red, printing the time for each.
