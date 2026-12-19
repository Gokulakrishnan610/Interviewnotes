# 11 – Comparison and Interview Questions

## 1. All ten on one page

| Pattern | Problem it solves | Classic trick | Pythonic shortcut | In Python itself |
|---|---|---|---|---|
| [Factory](01_factory_method.md) | Caller shouldn't pick the class | A method returns the interface | Dict of classes (registry) | `open()`, `datetime.fromisoformat()` |
| [Singleton](02_singleton.md) | Only one object | Override `__new__` | A module-level object | `None`, modules, `logging.getLogger(name)` |
| [Builder](03_builder.md) | Many optional parts | Chained setters + `build()` | Keyword args, `@dataclass` | `argparse`, SQLAlchemy queries |
| [Prototype](04_prototype.md) | Costly to create | `clone()` | `copy.deepcopy`, `dataclasses.replace` | `list.copy()`, `dict.copy()` |
| [Adapter](05_adapter.md) | Interface doesn't match | Wrap the adaptee | A small wrapper or function | `io.TextIOWrapper`, `cmp_to_key` |
| [Decorator](06_decorator.md) | Add features without subclass explosion | Same interface, wraps another | `@decorator` on functions | `@cache`, `@property` |
| [Facade](07_facade.md) | Subsystem too complex | One simple class in front | A module or function | `requests.get`, `shutil.copytree` |
| [Strategy](08_strategy.md) | `if-elif` choosing an algorithm | Algorithm behind an ABC | Pass a function | `sorted(key=...)` |
| [Observer](09_observer.md) | Many must know about a change | Subject keeps a list | Callbacks, an event bus | `logging` handlers, Django signals |
| [State](10_state.md) | Behaviour depends on state | A class per state | A transition dict | Parsers, `asyncio` task states |

## 2. Clue → pattern

| If you hear... | Think of |
|---|---|
| "create different types based on input", "hide the constructor" | **Factory** |
| "only one", "shared", "global", "config", "logger", "connection pool" | **Singleton** |
| "many optional fields", "immutable", "step by step" | **Builder** |
| "copy", "clone", "template", "expensive to create" | **Prototype** |
| "third-party", "legacy", "incompatible" | **Adapter** |
| "add-ons", "toppings", "extras", "logging/timing around a function" | **Decorator** |
| "simplify", "one entry point", "many subsystems" | **Facade** |
| "different algorithms", "pricing, discount, payment modes" | **Strategy** |
| "notify", "subscribe", "event", "alert when it changes" | **Observer** |
| "status", "lifecycle", "machine", "transitions" | **State** |

## 3. Patterns that look alike

| Pair | Difference in one line |
|---|---|
| Factory vs Builder | **Which** class, one call vs **how** to assemble one object, many calls |
| Factory Method vs Abstract Factory | One product vs a **family** of matching products |
| Builder vs Prototype | Build new vs copy existing |
| Adapter vs Decorator | Changes the interface vs keeps it and adds behaviour |
| Adapter vs Facade | One class → existing interface vs many classes → new simple interface |
| Decorator vs Proxy | Adds features vs controls access (lazy load, cache, permission) |
| Strategy vs State | Client picks vs states switch themselves |
| Observer vs Pub-Sub | Direct calls vs a broker in the middle |
| Singleton vs module | Object (can inherit, be swapped in tests) vs the simple Python default |

## 4. Patterns and SOLID

| Principle | One line | Patterns that apply it |
|---|---|---|
| **S** Single Responsibility | One class, one reason to change | Builder, Facade, State |
| **O** Open/Closed | Add code, don't edit old code | Factory Method, Decorator, Strategy, Observer, State |
| **L** Liskov Substitution | A subclass must work wherever its parent works | Every pattern with an ABC |
| **I** Interface Segregation | Small, focused interfaces | `Observer.update()`, `PaymentStrategy.pay()` |
| **D** Dependency Inversion | Depend on abstractions | Strategy, Observer, Adapter |

## 5. How to answer an LLD question (the template)
1. **Clarify requirements.** Ask, then write them down, and say what is **out of scope**.
2. **Nouns → classes.** Vehicle, Spot, Ticket, Lot.
3. **Verbs → methods.** park, unpark, find_spot, calculate_fee.
4. **Relationships.** is-a (inheritance), has-a (composition), uses (association). Draw the class diagram.
5. **Code the core flow** with an `ABC` for the parts that vary.
6. **Name the patterns** you used and why.
7. **Extensions.** Concurrency (locks), more types, persistence, scaling.

## 6. Patterns inside classic LLD questions

| LLD question | Patterns you can use |
|---|---|
| [Parking lot](../5_projects/2_lld_parking_lot/README.md) | Singleton (the lot), Factory (vehicles), Strategy (fees) |
| Vending machine / ATM | State, Singleton |
| Elevator | State (moving/idle), Strategy (which lift to send), Observer (floor display) |
| Food delivery / ride booking | Strategy (pricing, matching), Observer (status updates), Factory, Facade (place order) |
| Library management | Factory (item types), Observer (reservation available), Strategy (fine rules) |
| Snake and ladder / Tic-tac-toe | Factory (pieces/players), Strategy (player moves), State (game status) |
| Logger | Singleton, Chain of Responsibility (levels), Observer (handlers) |
| Splitwise | Strategy (equal, exact, percent split), Observer (balance updates) |

## 7. Quick questions
1. **What is a design pattern?** A proven, reusable solution to a common design problem; a template, not code you import.
2. **Who wrote the original book?** The "Gang of Four" (Gamma, Helm, Johnson, Vlissides), 1994: 23 patterns.
3. **Are design patterns less needed in Python?** Some become simpler (Strategy as functions, Singleton as a module, Builder as keyword args), but the **ideas** still apply, and interviews ask the classic forms.
4. **Composition over inheritance?** Prefer "has-a" for flexibility; Strategy, Decorator, State and Adapter all use composition.
5. **What is dependency injection?** Pass a class its dependencies (for example a DAO) from outside instead of creating them inside. It makes testing and swapping easy. The [MVC project](../5_projects/1_mvc_student_app/README.md) does this in `main.py`.
