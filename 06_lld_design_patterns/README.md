# Low-Level Design: Design Patterns

A design pattern is a **tested answer to a problem that keeps coming back** in object-oriented code. It is not a library you import. It is a way of arranging classes and interfaces that many developers have already found works well.

Read [OOP](../05_java/3_oops/01_class_object_constructor.md) first. Every pattern here uses interfaces, inheritance and polymorphism.

## The three families

```mermaid
flowchart TB
    DP[Design patterns] --> C[Creational<br/>HOW objects are made]
    DP --> S[Structural<br/>HOW classes are joined]
    DP --> B[Behavioural<br/>HOW objects talk and act]
    C --> C1[Factory Method]
    C --> C2[Singleton]
    C --> C3[Builder]
    C --> C4[Prototype]
    S --> S1[Adapter]
    S --> S2[Decorator]
    S --> S3[Facade]
    B --> B1[Strategy]
    B --> B2[Observer]
    B --> B3[State]
```

| # | Pattern | Family | One line | Practice |
|---|---|---|---|---|
| 01 | [Factory Method](01_factory_method.md) | Creational | Let one method decide **which class** to create | [NeetCode](https://neetcode.io/problems/factory/question) |
| 02 | [Singleton](02_singleton.md) | Creational | Only **one object** of a class, shared by all | [NeetCode](https://neetcode.io/problems/singleton/question) |
| 03 | [Builder](03_builder.md) | Creational | Build a big object **step by step** | [NeetCode](https://neetcode.io/problems/builder/question) |
| 04 | [Prototype](04_prototype.md) | Creational | Make a new object by **copying** an existing one | [NeetCode](https://neetcode.io/problems/prototype/question) |
| 05 | [Adapter](05_adapter.md) | Structural | Make a class fit an interface it **doesn't match** | [NeetCode](https://neetcode.io/problems/adapter/question) |
| 06 | [Decorator](06_decorator.md) | Structural | **Wrap** an object to add features at run time | [NeetCode](https://neetcode.io/problems/decorator/question) |
| 07 | [Facade](07_facade.md) | Structural | One **simple front door** to a complex system | [NeetCode](https://neetcode.io/problems/facade/question) |
| 08 | [Strategy](08_strategy.md) | Behavioural | Swap the **algorithm** without changing the user | [NeetCode](https://neetcode.io/problems/strategy/question) |
| 09 | [Observer](09_observer.md) | Behavioural | When one object changes, **notify** all its subscribers | [NeetCode](https://neetcode.io/problems/observer/question) |
| 10 | [State](10_state.md) | Behavioural | The object **behaves differently** in each state | [NeetCode](https://neetcode.io/problems/state/question) |
| 11 | [Comparison and interview questions](11_comparison_and_interview.md) | All | Which pattern for which clue, look-alike patterns, quick Q&A | |

## How each file is laid out
0. **Real-world scenarios** (at the top): the places in real projects where you will meet the pattern, the signs that you need it, and when not to use it. Read this first, then read the theory below it.
1. **The problem**: what goes wrong without the pattern.
2. **The idea**: the definition in one line and a real-life example.
3. **Class diagram**: the roles and how they connect.
4. **Code**: a complete Java program you can run, with its output.
5. **When to use it**, pros and cons, and where Java itself uses it.
6. **Interview questions** and a "Try yourself" exercise.

## How to read a class diagram

| Arrow | Meaning | Java |
|---|---|---|
| `A <|-- B` (hollow triangle, solid line) | B **extends** A | `class B extends A` |
| `A <|.. B` (hollow triangle, dotted line) | B **implements** A | `class B implements A` |
| `A *-- B` (filled diamond) | A **owns** B; B dies with A | a field created inside A |
| `A o-- B` (hollow diamond) | A **has** B; B can live alone | a field passed in from outside |
| `A --> B` | A **uses** or knows B | a field or parameter of type B |

## How to answer "use a design pattern here" in an interview
1. Say the **problem** in one line: "Adding a new payment type means editing this `if-else`."
2. Name the **pattern** and why it fits: "Strategy, because the algorithm changes but the caller doesn't."
3. Draw the **roles**: interface, concrete classes, the class that uses them.
4. Write the **code** for one or two concrete classes only.
5. Say the **trade-off**: "More classes, but adding a new type needs no change to old code (Open/Closed)."

## Suggested order
Read 01 → 10 in order, one or two a day. Type each program yourself and run it. Then read file 11 and do the NeetCode problems.
