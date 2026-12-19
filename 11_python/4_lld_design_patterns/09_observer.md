# 09 – Observer Pattern

**Family:** Behavioural · **Practice:** [NeetCode – Observer](https://neetcode.io/problems/observer/question)

## Real-world scenarios
> **In short:** use an Observer when **one object changes** and **many others must be told**, without the first one knowing who they are.

1. **Order status (Swiggy, Amazon).** When an order becomes "out for delivery", the app, SMS service and email service all react.
2. **YouTube subscriptions.** A new video notifies every subscriber.
3. **Stock price alerts.** Many users watch one share price.
4. **GUI buttons.** On click, every registered listener runs.

## 1. The problem

```python
class Order:
    def set_status(self, status):
        self.status = status
        print("app:", status)        # Order must know every receiver,
        print("sms:", status)        # and must be edited to add a new one

Order().set_status("shipped")
```

Output:

```text
app: shipped
sms: shipped
```

## 2. The idea
> **Observer:** the **subject** keeps a list of **observers**. When its state changes, it calls `update()` on each one. Observers can subscribe and unsubscribe at run time.

```mermaid
classDiagram
    class Subject {
        -observers list
        +subscribe(o)
        +unsubscribe(o)
        +notify(event)
    }
    class Observer {
        <<abstract>>
        +update(event)
    }
    class AppNotifier
    class SmsNotifier
    class EmailNotifier
    Observer <|-- AppNotifier
    Observer <|-- SmsNotifier
    Observer <|-- EmailNotifier
    Subject o-- Observer : many
    class Order
    Subject <|-- Order
```

```mermaid
sequenceDiagram
    participant Order
    participant App as AppNotifier
    participant Sms as SmsNotifier
    Order->>Order: set_status("shipped")
    Order->>App: update(order, "shipped")
    Order->>Sms: update(order, "shipped")
```

## 3. Classic code

```python
from abc import ABC, abstractmethod

class Observer(ABC):
    @abstractmethod
    def update(self, order, status): ...

class Subject:
    def __init__(self):
        self._observers = []
    def subscribe(self, o):
        self._observers.append(o)
    def unsubscribe(self, o):
        self._observers.remove(o)
    def notify(self, *args):
        for o in self._observers:
            o.update(*args)

class Order(Subject):
    def __init__(self, oid):
        super().__init__()
        self.oid, self.status = oid, "placed"
    def set_status(self, status):
        self.status = status
        self.notify(self, status)              # Order doesn't know who is listening

class AppNotifier(Observer):
    def update(self, order, status):
        print(f"  app  : order #{order.oid} is {status}")

class SmsNotifier(Observer):
    def update(self, order, status):
        print(f"  sms  : #{order.oid} {status.upper()}")

class Analytics(Observer):
    def __init__(self):
        self.events = []
    def update(self, order, status):
        self.events.append(status)

order = Order(42)
app, sms, stats = AppNotifier(), SmsNotifier(), Analytics()
for o in (app, sms, stats):
    order.subscribe(o)
print("shipped:")
order.set_status("shipped")
order.unsubscribe(sms)                          # user turned off SMS
print("delivered:")
order.set_status("delivered")
print("analytics saw:", stats.events)
```

Output:

```text
shipped:
  app  : order #42 is shipped
  sms  : #42 SHIPPED
delivered:
  app  : order #42 is delivered
analytics saw: ['shipped', 'delivered']
```

## 4. The Pythonic way: callbacks
Observers with one method can just be **functions** (callbacks). A small event bus keyed by event name:

```python
from collections import defaultdict

class EventBus:
    def __init__(self):
        self.handlers = defaultdict(list)
    def on(self, event):                     # used as a decorator
        def register(fn):
            self.handlers[event].append(fn)
            return fn
        return register
    def emit(self, event, **data):
        for fn in self.handlers[event]:
            fn(**data)

bus = EventBus()

@bus.on("video_uploaded")
def notify_subscribers(channel, title):
    print(f"New video on {channel}: {title}")

@bus.on("video_uploaded")
def update_feed(channel, title):
    print(f"Feed updated with '{title}'")

@bus.on("comment")
def alert_owner(channel, title):
    print("new comment")

bus.emit("video_uploaded", channel="GK Codes", title="Two pointers in Python")
```

Output:

```text
New video on GK Codes: Two pointers in Python
Feed updated with 'Two pointers in Python'
```

## 5. When to use it

| Pros | Cons |
|---|---|
| Subject and observers are loosely coupled | Order of notification is not guaranteed by design |
| Add or remove observers at run time (Open/Closed) | Forgetting to unsubscribe keeps objects alive (memory leak) |
| One change reaches many places | Long chains of updates are hard to debug |

**In Python itself:** `tkinter` `button.bind(...)` callbacks, Django signals (`post_save`), `logging` handlers (one logger, many handlers), `asyncio` future callbacks (`add_done_callback`). Use `weakref.WeakSet` to hold observers without keeping them alive.

## 6. Interview questions
1. **Observer vs Pub-Sub?** Observer: the subject calls observers **directly** and knows the list. Pub-Sub: a **broker** (Kafka, Redis, an event bus) sits in the middle; publisher and subscribers don't know each other.
2. **Push vs pull model?** Push sends the data in `update(data)`; pull sends only "something changed" and observers read what they need from the subject.
3. **How do you avoid memory leaks?** Unsubscribe, or store observers in a `weakref.WeakSet`.
4. **Which SOLID principle?** Open/Closed and Dependency Inversion (the subject depends on `Observer`, not concrete classes).

## 7. Try yourself
1. Build a `Stock` subject with `set_price()`; observers print an alert only when the price crosses their own limit.
2. Add an `EmailNotifier` that subscribes only to the "delivered" status.
