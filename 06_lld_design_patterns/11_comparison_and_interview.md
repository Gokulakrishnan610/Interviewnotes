# 11 – Comparison and Interview Questions

## 1. All ten on one page

| Pattern | Problem it solves | Key trick | Java example |
|---|---|---|---|
| [Factory Method](01_factory_method.md) | Caller shouldn't pick the concrete class | A method returns the interface | `Calendar.getInstance()` |
| [Singleton](02_singleton.md) | Only one object must exist | Private constructor + static `getInstance()` | `Runtime.getRuntime()` |
| [Builder](03_builder.md) | Too many constructor parameters | Chained setters + `build()` | `StringBuilder` |
| [Prototype](04_prototype.md) | Creating from scratch is costly | `copy()` / `clone()` | `ArrayList.clone()` |
| [Adapter](05_adapter.md) | Interface doesn't match | Implement target, call adaptee | `InputStreamReader` |
| [Decorator](06_decorator.md) | Add features without subclass explosion | Same interface, wraps another | `BufferedReader` |
| [Facade](07_facade.md) | Subsystem too complex to use | One simple class in front | `JdbcTemplate` |
| [Strategy](08_strategy.md) | `if-else` choosing an algorithm | Algorithm behind an interface, swappable | `Comparator` |
| [Observer](09_observer.md) | Many objects need to know about a change | Subject keeps a list and notifies | `ActionListener` |
| [State](10_state.md) | Behaviour depends on state, `if (state)` everywhere | Each state is a class and picks the next | Vending machine, order status |

## 2. Clue → pattern
When you read an interview question, look for these words.

| If you hear... | Think of |
|---|---|
| "create different types based on input", "hide `new`" | **Factory** |
| "only one", "shared", "global access", "config", "logger" | **Singleton** |
| "many optional fields", "immutable", "step by step" | **Builder** |
| "copy", "clone", "template object", "expensive to create" | **Prototype** |
| "third-party", "legacy", "incompatible interface" | **Adapter** |
| "add-ons", "toppings", "extras", "at run time", "combine features" | **Decorator** |
| "simplify", "one entry point", "many subsystems" | **Facade** |
| "different algorithms", "pricing/discount/payment modes", "switch at run time" | **Strategy** |
| "notify", "subscribe", "event", "alert when it changes" | **Observer** |
| "status", "lifecycle", "machine", "transitions" | **State** |

## 3. Patterns that look alike

```mermaid
flowchart TB
    subgraph Wrap another object
    A[Adapter<br/>CHANGES the interface]
    D[Decorator<br/>SAME interface, ADDS behaviour]
    P[Proxy<br/>SAME interface, CONTROLS access]
    F[Facade<br/>NEW simple interface for MANY classes]
    end
    subgraph Hold an object behind an interface
    S[Strategy<br/>CLIENT chooses, no transitions]
    ST[State<br/>object CHANGES ITSELF between states]
    end
```

| Pair | Difference in one line |
|---|---|
| Factory vs Builder | Factory: **which** class, one call. Builder: **how** to assemble one object, many calls. |
| Factory Method vs Abstract Factory | One product vs a **family** of matching products. |
| Builder vs Prototype | Build new step by step vs copy an existing one. |
| Adapter vs Decorator | Adapter changes the interface; Decorator keeps it and adds features. |
| Adapter vs Facade | Adapter: one class → existing interface. Facade: many classes → new simple interface. |
| Decorator vs Proxy | Decorator adds features; Proxy controls access (lazy load, security, cache). |
| Strategy vs State | Strategy: client picks, strategies independent. State: states switch themselves. |
| Observer vs Pub-Sub | Observer: subject calls observers directly. Pub-Sub: a broker in the middle. |
| Singleton vs static class | Singleton is an object: can implement interfaces, be lazy, be passed around. |

## 4. Patterns and SOLID

| Principle | Patterns that apply it |
|---|---|
| **S** Single Responsibility | Builder (building logic apart), Facade, State (one state per class) |
| **O** Open/Closed | Factory Method, Decorator, Strategy, Observer, State |
| **L** Liskov Substitution | Every pattern that uses an interface: any concrete class must work in its place |
| **I** Interface Segregation | Small interfaces like `Observer.update()` or `PaymentStrategy.pay()` |
| **D** Dependency Inversion | Strategy, Observer, Adapter: depend on the interface, not the class |

## 5. Patterns inside LLD questions
Classic LLD questions are mostly these patterns joined together.

| LLD question | Patterns you can use |
|---|---|
| [Parking lot](../02_lld_parking_lot/README.md) | Singleton (the lot), Factory (vehicle/spot), Strategy (fee calculation, spot choosing) |
| Vending machine / ATM | State, Singleton |
| Elevator | State (moving/idle), Strategy (which elevator to send), Observer (floor display) |
| Food delivery / ride booking | Strategy (pricing, matching), Observer (order status updates), Factory |
| Notification system | Observer, Factory (channel), Decorator (add channels) |
| Logger | Singleton, Chain of Responsibility (log levels), Strategy (output) |
| Coffee / pizza ordering | Decorator (add-ons), Builder (custom order) |
| Payment gateway | Strategy, Adapter (third-party APIs), Facade |

## 6. Rapid-fire questions
1. **What is a design pattern?** A reusable, named solution to a common design problem. A template, not code to copy.
2. **Who wrote the original book?** The "Gang of Four" (GoF): Gamma, Helm, Johnson, Vlissides, 1994. 23 patterns in 3 families.
3. **Name the 3 families.** Creational, Structural, Behavioural.
4. **Most used patterns in Java code?** Singleton, Factory, Builder, Strategy, Observer, Decorator.
5. **Is Singleton an anti-pattern?** It can be: it is global state and hard to test. Prefer dependency injection (Spring beans are singletons managed by the container).
6. **Thread-safe Singleton in one line?** `enum Config { INSTANCE; }`
7. **Why `volatile` in double-checked locking?** Stops another thread from seeing a half-built object.
8. **Shallow vs deep copy?** Shallow shares inner objects; deep copies them too.
9. **Which pattern does `java.io` use heavily?** Decorator.
10. **Which pattern is `Comparator`?** Strategy.
11. **Which pattern is an event listener?** Observer.
12. **Which pattern does Spring's `JdbcTemplate` follow?** Facade (and Template Method).
13. **Which pattern removes a `switch` on type when creating objects?** Factory Method.
14. **Which pattern removes a `switch` on type when choosing behaviour?** Strategy.
15. **Which pattern removes a `switch` on status?** State.
16. **Composition or inheritance: which do most patterns prefer?** Composition ("has-a"), because it can change at run time.
17. **When should you NOT use a pattern?** When the problem is small. A pattern adds classes; use it only when it removes real pain.

## 7. Practice on NeetCode
Do them in this order after reading each file:

1. [Factory Method](https://neetcode.io/problems/factory/question)
2. [Singleton](https://neetcode.io/problems/singleton/question)
3. [Builder](https://neetcode.io/problems/builder/question)
4. [Prototype](https://neetcode.io/problems/prototype/question)
5. [Adapter](https://neetcode.io/problems/adapter/question)
6. [Decorator](https://neetcode.io/problems/decorator/question)
7. [Facade](https://neetcode.io/problems/facade/question)
8. [Strategy](https://neetcode.io/problems/strategy/question)
9. [Observer](https://neetcode.io/problems/observer/question)
10. [State](https://neetcode.io/problems/state/question)
