# 07 – Facade Pattern

**Family:** Structural · **Practice:** [NeetCode – Facade](https://neetcode.io/problems/facade/question)

## Real-world scenarios
> **In short:** use a Facade to give **one simple method** in front of **many classes** that must be called in the right order.

1. **Placing an order (Swiggy, Amazon).** Check stock, take payment, create the order, assign delivery, send a notification: the app just calls `place_order()`.
2. **Booking a movie.** Seat lock, payment, ticket, SMS.
3. **Starting a computer.** CPU, memory, disk: the user presses one power button.
4. **Video conversion libraries.** `convert("a.mp4", "gif")` hides codecs, frames and buffers.

## 1. The problem
Every caller must know five classes and the exact order to call them. If the order changes, every caller changes.

## 2. The idea
> **Facade:** one class with a simple interface that coordinates a complex **subsystem**. The subsystem classes still exist and can still be used directly.

```mermaid
classDiagram
    class OrderFacade {
        +place_order(user, item, qty) str
    }
    class Inventory {
        +reserve(item, qty) bool
    }
    class Payment {
        +charge(user, amount) bool
    }
    class Delivery {
        +assign(order_id) str
    }
    class Notifier {
        +send(user, msg)
    }
    OrderFacade --> Inventory
    OrderFacade --> Payment
    OrderFacade --> Delivery
    OrderFacade --> Notifier
    class App
    App --> OrderFacade : only knows this
```

## 3. Code

```python
class Inventory:
    stock = {"biryani": 3, "dosa": 0}
    def reserve(self, item, qty):
        if self.stock.get(item, 0) >= qty:
            self.stock[item] -= qty
            return True
        return False
    def release(self, item, qty):
        self.stock[item] += qty

class Payment:
    wallet = {"gk": 300}
    def charge(self, user, amount):
        if self.wallet.get(user, 0) >= amount:
            self.wallet[user] -= amount
            return True
        return False

class Delivery:
    def assign(self, order_id):
        return f"rider R{order_id % 7 + 1}"

class Notifier:
    def send(self, user, msg):
        print(f"  [SMS to {user}] {msg}")

class OrderFacade:
    PRICE = {"biryani": 180, "dosa": 60}

    def __init__(self):
        self.inventory, self.payment = Inventory(), Payment()
        self.delivery, self.notifier = Delivery(), Notifier()
        self.next_id = 100

    def place_order(self, user, item, qty=1):
        if not self.inventory.reserve(item, qty):
            return f"{item}: out of stock"
        if not self.payment.charge(user, self.PRICE[item] * qty):
            self.inventory.release(item, qty)          # undo the reservation
            return f"{item}: payment failed"
        self.next_id += 1
        rider = self.delivery.assign(self.next_id)
        self.notifier.send(user, f"order #{self.next_id} confirmed, {rider} is on the way")
        return f"order #{self.next_id} placed"

shop = OrderFacade()
print(shop.place_order("gk", "dosa"))
print(shop.place_order("gk", "biryani"))
print(shop.place_order("gk", "biryani"))
print("stock left:", Inventory.stock)
```

Output:

```text
dosa: out of stock
  [SMS to gk] order #101 confirmed, rider R4 is on the way
order #101 placed
biryani: payment failed
stock left: {'biryani': 2, 'dosa': 0}
```

The caller made **one** call each time; the facade handled the order of steps and the undo when payment failed.

## 4. The Pythonic note
In Python a facade is often just a **module** or a **function** that hides a package: `requests.get(url)` is a facade over sessions, connection pools, retries and encodings; `shutil.copytree` hides many `os` calls; `json.dumps` hides the encoder class.

## 5. When to use it

| Pros | Cons |
|---|---|
| Callers learn one simple method | The facade can grow into a "god class" |
| Subsystem can change without touching callers | Hides features that some callers need (they can still use the subsystem directly) |
| Puts the step order and error handling in one place | |

## 6. Interview questions
1. **Facade vs Adapter?** Facade: a **new simple** interface over **many** classes. Adapter: makes **one** class fit an **existing** interface.
2. **Facade vs Mediator?** A facade is one-way (the client calls the subsystem); a mediator lets the parts talk to each other through it.
3. **Is a service layer a facade?** Often yes: `OrderService.place_order()` coordinates DAOs and other services.
4. **Which SOLID principle?** It reduces coupling (Law of Demeter / least knowledge) and keeps the step order in one place.

## 7. Try yourself
1. Write a `MovieBookingFacade.book(user, show, seats)` over `SeatLock`, `Payment` and `TicketPrinter`.
2. Add a `cancel_order` method that refunds and restocks.
