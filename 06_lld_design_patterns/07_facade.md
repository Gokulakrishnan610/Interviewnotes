# 07 – Facade Pattern

**Family:** Structural · **Practice:** [NeetCode – Facade](https://neetcode.io/problems/facade/question)

## Real-world scenarios (read this first)

> **In short:** use a Facade when clients must call **many classes in the right order** to do one common job, and you want to give them **one simple method** instead.

### Where you will use it
1. **E-commerce "Place order".** Stock check, payment, invoice, shipping, email, loyalty points. Web, mobile and admin screens all call `orderFacade.placeOrder(...)`, not six services.
2. **Booking (travel, movies, hotels).** `bookTrip()` reserves a flight, a hotel and a cab, and takes one payment. The user sees one button.
3. **Service layer in a web app.** A controller calls `StudentService.enroll(id, course)`; the service talks to several DAOs, checks rules and sends mail. In your [MVC project](../01_mvc_crud_student/README.md) the Controller plays this role.
4. **Wrapping a complex library.** Sending an email with JavaMail needs `Session`, `Properties`, `MimeMessage`, `Transport`. Your own `EmailHelper.send(to, subject, body)` hides all of it. Spring's `JdbcTemplate` hides connection, statement, result set and closing.
5. **Start-up and shut-down.** `App.start()` loads config, opens the DB pool, warms the cache and starts the scheduler, in the right order.
6. **Smart home / home theatre.** "Movie mode" dims lights, closes curtains, turns on the projector and sets the volume.

### Signs you need it
- The same sequence of 4–5 calls is copied in many places.
- New team members keep calling the steps in the wrong order.
- A controller or UI class imports half the project.

### Don't use it when
- There are only one or two classes to call. A facade would only add a layer.
- Clients need fine control over each step. Give them the subsystem directly (the facade can still exist for the common case).

## 1. The problem
Placing an online order touches many classes, in the right order:

```java
if (inventory.isAvailable(item)) {
    inventory.reserve(item);
    long id = payment.charge(user, price);
    if (id > 0) {
        shipping.createShipment(user.address, item);
        email.send(user.email, "Order confirmed");
    } else {
        inventory.release(item);
    }
}
```

Every screen that places an order (website, mobile app, admin panel) must copy this. If the steps change, you edit all of them. The callers also depend on **five** classes.

## 2. The idea
> **Facade:** give a **simple, single entry point** to a complicated subsystem. The facade knows which classes to call and in what order. The client calls one method.

**Real life:** a hotel reception. You say "I want a room". Reception talks to housekeeping, billing and room service for you.

## 3. Class diagram

```mermaid
classDiagram
    class OrderFacade {
        +placeOrder(String item, int qty, String user) boolean
    }
    class Inventory {
        +isAvailable(String item, int qty) boolean
        +reserve(String item, int qty)
    }
    class PaymentService {
        +charge(String user, double amount) boolean
    }
    class ShippingService {
        +ship(String item, String user) String
    }
    class EmailService {
        +send(String user, String msg)
    }
    class Client
    Client --> OrderFacade : only knows this
    OrderFacade --> Inventory
    OrderFacade --> PaymentService
    OrderFacade --> ShippingService
    OrderFacade --> EmailService
```

## 4. Code

```java
import java.util.HashMap;
import java.util.Map;

class Inventory {
    private final Map<String, Integer> stock = new HashMap<>(Map.of("phone", 2, "laptop", 0));
    boolean isAvailable(String item, int qty) { return stock.getOrDefault(item, 0) >= qty; }
    void reserve(String item, int qty) {
        stock.put(item, stock.get(item) - qty);
        System.out.println("  Inventory: reserved " + qty + " " + item);
    }
    double price(String item) { return item.equals("phone") ? 15000 : 60000; }
}

class PaymentService {
    boolean charge(String user, double amount) {
        System.out.println("  Payment: charged " + user + " Rs." + amount);
        return true;
    }
}

class ShippingService {
    String ship(String item, String user) {
        System.out.println("  Shipping: " + item + " to " + user);
        return "TRK123";
    }
}

class EmailService {
    void send(String user, String msg) {
        System.out.println("  Email to " + user + ": " + msg);
    }
}

class OrderFacade {
    private final Inventory inventory = new Inventory();
    private final PaymentService payment = new PaymentService();
    private final ShippingService shipping = new ShippingService();
    private final EmailService email = new EmailService();

    boolean placeOrder(String item, int qty, String user) {
        System.out.println("Order: " + qty + " x " + item + " for " + user);
        if (!inventory.isAvailable(item, qty)) {
            email.send(user, item + " is out of stock");
            return false;
        }
        inventory.reserve(item, qty);
        payment.charge(user, inventory.price(item) * qty);
        String tracking = shipping.ship(item, user);
        email.send(user, "Order confirmed, tracking " + tracking);
        return true;
    }
}

public class FacadeDemo {
    public static void main(String[] args) {
        OrderFacade shop = new OrderFacade();          // the client sees ONE class
        System.out.println("Result: " + shop.placeOrder("phone", 1, "ravi"));
        System.out.println("Result: " + shop.placeOrder("laptop", 1, "priya"));
    }
}
```

Output:

```text
Order: 1 x phone for ravi
  Inventory: reserved 1 phone
  Payment: charged ravi Rs.15000.0
  Shipping: phone to ravi
  Email to ravi: Order confirmed, tracking TRK123
Result: true
Order: 1 x laptop for priya
  Email to priya: laptop is out of stock
Result: false
```

## 5. Flow

```mermaid
sequenceDiagram
    participant Client
    participant OrderFacade
    participant Inventory
    participant Payment
    participant Shipping
    participant Email
    Client->>OrderFacade: placeOrder("phone", 1, "ravi")
    OrderFacade->>Inventory: isAvailable / reserve
    OrderFacade->>Payment: charge
    OrderFacade->>Shipping: ship
    OrderFacade->>Email: send
    OrderFacade-->>Client: true
```

## 6. When to use it
- A subsystem has many classes and most clients need only a few common tasks.
- You want to **separate layers** (for example a service layer in front of DAOs).
- You want to reduce how many classes the client depends on.

| Pros | Cons |
|---|---|
| Client code is short and simple | The facade can grow into a "god class" |
| Client is not tied to subsystem classes | Hides power: special cases may still need the subsystem |
| Change the steps in one place | |

The subsystem classes are **still public**. Advanced users can call them directly. The facade is a shortcut, not a wall.

**In Java and frameworks:** `javax.faces.context.FacesContext`, Spring's `JdbcTemplate` (hides connection, statement, result set, closing). In the [MVC project](../01_mvc_crud_student/README.md), the Controller acts as a facade between the View and the DAO.

## 7. Interview questions
1. **Facade vs Adapter?** Facade **simplifies** many classes with a **new** interface. Adapter **converts** one class to an **existing** interface.
2. **Facade vs Mediator?** Facade is one-way: the client calls the facade, subsystems don't know it exists. Mediator is two-way: colleagues talk **through** the mediator.
3. **Does a facade add new behaviour?** No. It only orders and combines calls to existing classes.
4. **Which principle does it follow?** Least Knowledge (Law of Demeter): talk only to your close friends.

## 8. Try yourself
1. Add a `cancelOrder(item, qty, user)` method to the facade that releases stock, refunds, and emails.
2. Write a `HomeTheaterFacade` with `watchMovie(name)` that turns on the `Projector`, sets `Amplifier` volume, dims `Lights`, and plays the `Player`. Add `endMovie()`.
3. Write a `ComputerFacade.start()` that calls `Cpu.freeze()`, `Memory.load()`, `Disk.read()` and `Cpu.execute()` in order.
