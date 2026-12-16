# 08 – Strategy Pattern

**Family:** Behavioural · **Practice:** [NeetCode – Strategy](https://neetcode.io/problems/strategy/question)

## Real-world scenarios (read this first)

> **In short:** use a Strategy when there are **several ways to do the same job**, and you want to **pick or change the way at run time** without an `if-else` in the main code.

### Where you will use it
1. **Payment methods at checkout.** Card, UPI, wallet, net banking, cash on delivery. Each has its own fees and steps; the cart calls `strategy.pay(amount)`.
2. **Discounts and offers.** Flat ₹100 off, 10% off, buy-one-get-one, festival sale. Marketing adds a new offer every month: just add a new strategy class.
3. **Fare / pricing.** Ola/Uber: normal pricing, surge pricing, night pricing, pool pricing. A parking lot: hourly, flat-rate, weekend rate.
4. **Routing and maps.** Fastest route, shortest route, avoid tolls, walking route. The user switches the option and the same navigator uses a different algorithm.
5. **Sorting and ranking.** Sort products by price, rating, newest or popularity. In Java each is a `Comparator` passed to `list.sort(...)`.
6. **Choosing in LLD problems.** Which parking spot to give (nearest vs first free), which elevator to send, which delivery partner to assign, which server to route to in a load balancer (round robin vs least connections).
7. **File compression / export.** Export a report as PDF, Excel or CSV; compress as ZIP or GZIP.

### Signs you need it
- A method has a big `if-else` or `switch` that picks **how** to compute something.
- Business keeps adding "one more way" (a new offer, a new pricing rule).
- The user or a config setting chooses the behaviour.

### Don't use it when
- There are only two simple, stable cases that will never grow. An `if` is fine.

## 1. The problem
A navigation app calculates a route. The way to calculate depends on the mode:

```java
class Navigator {
    String route(String from, String to, String mode) {
        if (mode.equals("car"))       { /* 40 lines for roads */ }
        else if (mode.equals("walk")) { /* 30 lines for footpaths */ }
        else if (mode.equals("bus"))  { /* 50 lines for bus routes */ }
        ...
    }
}
```

- One huge method. Adding "bike" means editing `Navigator` again (breaks Open/Closed).
- You can't test the walking logic on its own.
- You can't change the mode while the program runs without more `if`s.

## 2. The idea
> **Strategy:** put each algorithm in **its own class** behind a common interface. The main class (the **context**) holds a strategy object and calls it. You can **swap** the strategy at any time.

**Real life:** going to the airport. You can take a cab, a bus or a train. The goal is the same; the way (strategy) is your choice, and you can change it if it starts raining.

## 3. Class diagram

```mermaid
classDiagram
    class PaymentStrategy {
        <<interface>>
        +pay(double amount) String
    }
    class CardPayment {
        -String cardNumber
        +pay(double amount) String
    }
    class UpiPayment {
        -String upiId
        +pay(double amount) String
    }
    class WalletPayment {
        -double balance
        +pay(double amount) String
    }
    class ShoppingCart {
        -PaymentStrategy strategy
        +setStrategy(PaymentStrategy s)
        +checkout(double amount)
    }
    PaymentStrategy <|.. CardPayment
    PaymentStrategy <|.. UpiPayment
    PaymentStrategy <|.. WalletPayment
    ShoppingCart o-- PaymentStrategy : uses
```

The **roles**:
- **Strategy** (`PaymentStrategy`): the common interface.
- **Concrete strategies** (`CardPayment`, ...): one algorithm each.
- **Context** (`ShoppingCart`): holds a strategy and calls it. It doesn't know which one it has.

## 4. Code

```java
interface PaymentStrategy {
    String pay(double amount);
}

class CardPayment implements PaymentStrategy {
    private final String cardNumber;
    CardPayment(String cardNumber) { this.cardNumber = cardNumber; }
    public String pay(double amount) {
        double fee = amount * 0.02;                          // each strategy has its own rules
        return "Card ****" + cardNumber.substring(cardNumber.length() - 4)
                + " paid Rs." + (amount + fee) + " (2% fee)";
    }
}

class UpiPayment implements PaymentStrategy {
    private final String upiId;
    UpiPayment(String upiId) { this.upiId = upiId; }
    public String pay(double amount) { return "UPI " + upiId + " paid Rs." + amount; }
}

class WalletPayment implements PaymentStrategy {
    private double balance;
    WalletPayment(double balance) { this.balance = balance; }
    public String pay(double amount) {
        if (amount > balance) return "Wallet: not enough balance (Rs." + balance + ")";
        balance -= amount;
        return "Wallet paid Rs." + amount + ", left Rs." + balance;
    }
}

class ShoppingCart {
    private PaymentStrategy strategy;
    void setStrategy(PaymentStrategy strategy) { this.strategy = strategy; }

    void checkout(double amount) {
        if (strategy == null) {
            System.out.println("Choose a payment method first");
            return;
        }
        System.out.println(strategy.pay(amount));          // no if-else here
    }
}

public class StrategyDemo {
    public static void main(String[] args) {
        ShoppingCart cart = new ShoppingCart();
        cart.checkout(100);

        cart.setStrategy(new CardPayment("4111222233334444"));
        cart.checkout(500);

        cart.setStrategy(new UpiPayment("ravi@okbank"));
        cart.checkout(500);

        cart.setStrategy(new WalletPayment(300));
        cart.checkout(200);
        cart.checkout(200);

        // Java 8: a strategy with one method can be a lambda
        cart.setStrategy(amount -> "Cash on delivery: Rs." + amount);
        cart.checkout(150);
    }
}
```

Output:

```text
Choose a payment method first
Card ****4444 paid Rs.510.0 (2% fee)
UPI ravi@okbank paid Rs.500.0
Wallet paid Rs.200.0, left Rs.100.0
Wallet: not enough balance (Rs.100.0)
Cash on delivery: Rs.150.0
```

## 5. Before and after

```mermaid
flowchart LR
    subgraph Before
    A[checkout] --> B{mode?}
    B -->|card| C[card code]
    B -->|upi| D[upi code]
    B -->|wallet| E[wallet code]
    end
    subgraph After
    F[checkout] --> G[strategy.pay]
    end
```

## 6. When to use it
- Many versions of one algorithm (sorting, pricing, discount, route, compression, payment).
- You see a big `if-else` or `switch` that picks the behaviour.
- The behaviour should be chosen or changed **at run time**.

| Pros | Cons |
|---|---|
| Removes `if-else` chains | More classes |
| Add a strategy without touching the context (Open/Closed) | The client must know which strategy to choose |
| Each algorithm can be tested alone | Overkill for 2 tiny cases |

**In Java itself:** `Comparator` is the textbook example.

```java
list.sort(Comparator.comparing(Student::getName));   // strategy: by name
list.sort(Comparator.comparing(Student::getMarks));  // strategy: by marks
```

Also `ThreadPoolExecutor`'s `RejectedExecutionHandler`, and `javax.servlet.Filter`.

## 7. Interview questions
1. **Strategy vs State?** The class diagrams are almost the same. In Strategy, the **client** chooses the algorithm and strategies don't know each other. In State, the **states change themselves** (one state sets the next).
2. **Strategy vs Factory?** Factory is about **creating** objects. Strategy is about **choosing behaviour**. They are often used together: a factory returns the right strategy.
3. **Strategy vs Template Method?** Strategy uses **composition** (swap the whole algorithm object). Template Method uses **inheritance** (a subclass fills in some steps of a fixed algorithm).
4. **How does it follow SOLID?** Open/Closed (new strategy = new class), Single Responsibility (one algorithm per class), Dependency Inversion (context depends on the interface).

## 8. Try yourself
1. Write `DiscountStrategy` with `NoDiscount`, `PercentDiscount(10)` and `FlatDiscount(100)`. A `Bill` uses one to compute the final amount.
2. Sort a `List<Student>` by name, then by marks (descending), then by age, using three `Comparator`s.
3. Write a `PaymentFactory.get(String mode)` that returns the right `PaymentStrategy`, and use it with `ShoppingCart`.
