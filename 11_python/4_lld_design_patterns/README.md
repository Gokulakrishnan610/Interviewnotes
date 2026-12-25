# Low-Level Design in Python: Design Patterns

The same ten patterns as the [Java design patterns](../../06_lld_design_patterns/README.md), written the **Python way**. Every program here was run on Python 3.12, and the output shown is its real output.

Read [OOP in Python](../6_oops/01_class_object_init_self.md) and the [OOP interview questions](../3_python_interview/04_oop_questions.md) first.

## How Python changes design patterns
Python has features that Java doesn't, so some patterns become much shorter:

| Python feature | Makes this pattern easy |
|---|---|
| Functions are objects (pass them, store them in a dict) | **Strategy**, **Factory**: a dict of classes or functions replaces the `switch` |
| A module is imported only once | **Singleton**: a module-level object is already a singleton |
| `copy.copy` / `copy.deepcopy` | **Prototype** |
| Keyword and default arguments, `@dataclass` | **Builder** is often not needed |
| `@decorator` syntax, `functools.wraps` | **Decorator** (wrapping functions) |
| Duck typing (no `implements`) | **Adapter**, **Observer**: any object with the right method works |
| `abc.ABC` + `@abstractmethod` | The "interface" in every pattern |

Interviewers still want the classic class-based version, so each page shows **both**: the classic version and the Pythonic shortcut.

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

| # | Pattern | Family | One line | Practice (choose Python) |
|---|---|---|---|---|
| 01 | [Factory Method](01_factory_method.md) | Creational | Let one place decide **which class** to create | [NeetCode](https://neetcode.io/problems/factory/question) |
| 02 | [Singleton](02_singleton.md) | Creational | Only **one object**, shared by all | [NeetCode](https://neetcode.io/problems/singleton/question) |
| 03 | [Builder](03_builder.md) | Creational | Build a big object **step by step** | [NeetCode](https://neetcode.io/problems/builder/question) |
| 04 | [Prototype](04_prototype.md) | Creational | Make a new object by **copying** one | [NeetCode](https://neetcode.io/problems/prototype/question) |
| 05 | [Adapter](05_adapter.md) | Structural | Make a class fit an interface it **doesn't match** | [NeetCode](https://neetcode.io/problems/adapter/question) |
| 06 | [Decorator](06_decorator.md) | Structural | **Wrap** an object or function to add features | [NeetCode](https://neetcode.io/problems/decorator/question) |
| 07 | [Facade](07_facade.md) | Structural | One **simple front door** to a complex system | [NeetCode](https://neetcode.io/problems/facade/question) |
| 08 | [Strategy](08_strategy.md) | Behavioural | Swap the **algorithm** without changing the user | [NeetCode](https://neetcode.io/problems/strategy/question) |
| 09 | [Observer](09_observer.md) | Behavioural | When one object changes, **notify** its subscribers | [NeetCode](https://neetcode.io/problems/observer/question) |
| 10 | [State](10_state.md) | Behavioural | The object **behaves differently** in each state | [NeetCode](https://neetcode.io/problems/state/question) |
| 11 | [Comparison and interview questions](11_comparison_and_interview.md) | All | Clue → pattern, look-alikes, an LLD answer template | |

## How each page is laid out
1. **Real-world scenarios**: where you will meet the pattern.
2. **The problem** without the pattern.
3. **The idea** in one line, with a class diagram.
4. **Classic code** (what interviewers expect), with its output.
5. **The Pythonic way**, with its output.
6. **When to use it**, where Python itself uses it, interview questions, try yourself.

## Projects that use these patterns
- [Parking lot in Python](../5_projects/2_lld_parking_lot/README.md): simple classes and inheritance, with ideas for where the patterns fit.
- [Student app (MVC) in Python](../5_projects/1_mvc_student_app/README.md): MVC with a DAO, using SQLite.
