# 06 – Decorator Pattern

**Family:** Structural · **Practice:** [NeetCode – Decorator](https://neetcode.io/problems/decorator/question)

## Real-world scenarios (read this first)

> **In short:** use a Decorator when you want to **add extra features to an object, in any combination, at run time**, without making a subclass for every combination.

### Where you will use it
1. **Coffee, pizza and food add-ons.** Base coffee + milk + extra shot + caramel. Each add-on wraps the order and adds its price and name. "Double milk" is just two wrappers.
2. **Notifications on several channels.** Start with email; wrap it with SMS; wrap that with Slack. The user chooses channels in settings, and you wrap only the chosen ones.
3. **Adding behaviour around a service without editing it.** Wrap a `DataService` with `LoggingDataService` (logs each call), then `CachingDataService` (returns cached results), then `RetryDataService` (tries again on failure). Each concern is one small class.
4. **Java I/O.** `new BufferedReader(new InputStreamReader(new FileInputStream("a.txt")))`: buffering and byte-to-character conversion are layers you stack.
5. **Text and UI formatting.** Bold, italic, underline on text; borders and scrollbars on a window; filters on a photo (brightness, then blur, then sepia).
6. **Pricing.** A base price wrapped with GST, then a festival discount, then a delivery charge. Each rule is a layer and the order is clear.
7. **Web frameworks.** Servlet filters and Spring's `@Transactional` / `@Cacheable` wrap your method with extra work before and after it runs.

### Signs you need it
- Class names like `CoffeeWithMilkAndSugar` start appearing.
- Features must be turned on or off per object, not per class.
- You want to add logging, caching or security around a class you shouldn't edit.

### Don't use it when
- There are only one or two fixed extras. A boolean field or one subclass is simpler.

## 1. The problem
A coffee shop sells coffee with any mix of extras: milk, sugar, cream, caramel. With inheritance you get a **class explosion**:

```text
Coffee, CoffeeWithMilk, CoffeeWithSugar, CoffeeWithMilkAndSugar,
CoffeeWithMilkAndCream, CoffeeWithMilkSugarAndCream, ...
```

4 extras → 2⁴ = 16 classes. And "double milk" is impossible. You also can't add milk **at run time** to an object that already exists.

## 2. The idea
> **Decorator:** **wrap** an object inside another object that has the **same interface**. The wrapper does its own extra work and passes the call on to the object inside. Wrappers can wrap wrappers.

**Real life:** you put on a shirt, then a sweater, then a jacket. You are still "a person", each layer adds warmth, and you choose the layers each morning.

## 3. Class diagram

```mermaid
classDiagram
    class Coffee {
        <<interface>>
        +cost() double
        +description() String
    }
    class SimpleCoffee {
        +cost() double
        +description() String
    }
    class CoffeeDecorator {
        <<abstract>>
        #Coffee inner
        +cost() double
        +description() String
    }
    class Milk
    class Sugar
    class Caramel
    Coffee <|.. SimpleCoffee
    Coffee <|.. CoffeeDecorator
    CoffeeDecorator o-- Coffee : wraps
    CoffeeDecorator <|-- Milk
    CoffeeDecorator <|-- Sugar
    CoffeeDecorator <|-- Caramel
```

The key trick: `CoffeeDecorator` **is a** `Coffee` **and has a** `Coffee`.

## 4. Code

```java
interface Coffee {
    double cost();
    String description();
}

class SimpleCoffee implements Coffee {
    public double cost() { return 50; }
    public String description() { return "Coffee"; }
}

abstract class CoffeeDecorator implements Coffee {
    protected final Coffee inner;
    CoffeeDecorator(Coffee inner) { this.inner = inner; }

    public double cost() { return inner.cost(); }               // pass the call on
    public String description() { return inner.description(); }
}

class Milk extends CoffeeDecorator {
    Milk(Coffee c) { super(c); }
    public double cost() { return inner.cost() + 15; }
    public String description() { return inner.description() + " + Milk"; }
}

class Sugar extends CoffeeDecorator {
    Sugar(Coffee c) { super(c); }
    public double cost() { return inner.cost() + 5; }
    public String description() { return inner.description() + " + Sugar"; }
}

class Caramel extends CoffeeDecorator {
    Caramel(Coffee c) { super(c); }
    public double cost() { return inner.cost() + 30; }
    public String description() { return inner.description() + " + Caramel"; }
}

public class DecoratorDemo {
    static void print(Coffee c) {
        System.out.println(c.description() + " = Rs." + c.cost());
    }

    public static void main(String[] args) {
        Coffee plain = new SimpleCoffee();
        print(plain);

        Coffee latte = new Milk(new SimpleCoffee());
        print(latte);

        Coffee fancy = new Caramel(new Sugar(new Milk(new Milk(new SimpleCoffee()))));
        print(fancy);

        Coffee order = new SimpleCoffee();          // add extras at run time
        String[] extras = {"milk", "sugar"};
        for (String e : extras) {
            if (e.equals("milk")) order = new Milk(order);
            if (e.equals("sugar")) order = new Sugar(order);
        }
        print(order);
    }
}
```

Output:

```text
Coffee = Rs.50.0
Coffee + Milk = Rs.65.0
Coffee + Milk + Milk + Sugar + Caramel = Rs.115.0
Coffee + Milk + Sugar = Rs.70.0
```

## 5. How the call travels through the layers

```mermaid
flowchart LR
    C[Caramel<br/>+30] --> S[Sugar<br/>+5] --> M2[Milk<br/>+15] --> M1[Milk<br/>+15] --> B[SimpleCoffee<br/>50]
```

`fancy.cost()` asks Caramel → Caramel asks Sugar → ... → SimpleCoffee returns 50 → each layer adds its part on the way back: 50 + 15 + 15 + 5 + 30 = **115**.

## 6. When to use it
- You want to add features to **single objects**, not to the whole class.
- Features can be **combined** in any order and amount.
- Subclassing would cause too many classes, or the class is `final`.

| Pros | Cons |
|---|---|
| Add or remove features at run time | Many small classes |
| Combine features freely | Order of wrapping can matter and confuse |
| Open/Closed: new extra = new class | Debugging through many layers is harder |

**In Java itself:** the I/O streams.

```java
BufferedReader r = new BufferedReader(new InputStreamReader(new FileInputStream("a.txt")));
```

`BufferedReader` adds buffering around another `Reader`. Also `Collections.unmodifiableList(list)` and `Collections.synchronizedList(list)`.

## 7. Interview questions
1. **Decorator vs inheritance?** Inheritance adds behaviour to a **class** at compile time. Decorator adds it to an **object** at run time, and you can stack them.
2. **Decorator vs Adapter?** Decorator keeps the **same** interface. Adapter **changes** it.
3. **Decorator vs Proxy?** Both wrap with the same interface. Decorator **adds** features; Proxy **controls access** (lazy loading, security, caching).
4. **Why does the abstract decorator implement `Coffee`?** So a decorated coffee can be used anywhere a `Coffee` is expected, and can be wrapped again.
5. **Where does Java use it?** `java.io`: `BufferedInputStream`, `DataInputStream`, `BufferedReader`.

## 8. Try yourself
1. Add a `WhippedCream` (+Rs.20) decorator. Which existing classes did you change? (Answer: none.)
2. Write a `Notifier` interface with `send(String msg)`. Base: `EmailNotifier`. Decorators: `SmsNotifier`, `SlackNotifier`. `new Slack(new Sms(new Email()))` must send on all three.
3. Write a `TextFormatter` with decorators `Bold` (`<b>..</b>`), `Italic` and `Upper`. Does `new Bold(new Upper(x))` give the same as `new Upper(new Bold(x))`?
