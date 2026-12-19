# 03 – Builder Pattern

**Family:** Creational · **Practice:** [NeetCode – Builder](https://neetcode.io/problems/builder/question)

## Real-world scenarios
> **In short:** use a Builder when an object has **many optional parts** and is assembled **step by step**.

1. **Pizza or burger order.** Size, crust, cheese, toppings, extra sauce: most are optional.
2. **SQL query builders.** `Query().select("name").where("age > 18").order_by("name").limit(10)`.
3. **HTTP requests.** URL, headers, query params, body, timeout.
4. **Reports or resumes.** Add a header, then sections, then a footer.

## 1. The problem

```python
class Pizza:
    def __init__(self, size, crust, cheese, olives, corn, paneer, jalapeno):
        self.parts = [size, crust, cheese, olives, corn, paneer, jalapeno]

p = Pizza("large", "thin", True, False, True, False, True)
print(p.parts)
```

Output:

```text
['large', 'thin', True, False, True, False, True]
```

What does the fifth `True` mean? This is the **telescoping constructor** problem: long, unreadable and easy to get wrong.

## 2. The idea
> **Builder:** a separate object collects the parts one call at a time, then `build()` returns the finished object.

```mermaid
classDiagram
    class PizzaBuilder {
        -size str
        -toppings list
        +crust(kind) PizzaBuilder
        +cheese() PizzaBuilder
        +add(topping) PizzaBuilder
        +build() Pizza
    }
    class Pizza {
        +size str
        +crust str
        +cheese bool
        +toppings tuple
    }
    PizzaBuilder ..> Pizza : builds
```

## 3. Classic code: a fluent builder
Each method returns `self`, so the calls can be **chained**.

```python
class Pizza:
    def __init__(self, size, crust, cheese, toppings):
        self.size, self.crust, self.cheese, self.toppings = size, crust, cheese, tuple(toppings)

    def __repr__(self):
        extra = ", ".join(self.toppings) or "no toppings"
        return f"{self.size} {self.crust}-crust pizza, cheese={self.cheese}, {extra}"

class PizzaBuilder:
    def __init__(self, size):               # the one required part
        self._size = size
        self._crust = "regular"
        self._cheese = False
        self._toppings = []

    def crust(self, kind):
        self._crust = kind
        return self

    def cheese(self):
        self._cheese = True
        return self

    def add(self, topping):
        self._toppings.append(topping)
        return self

    def build(self):
        if self._size not in ("small", "medium", "large"):
            raise ValueError("bad size: " + self._size)
        return Pizza(self._size, self._crust, self._cheese, self._toppings)

p = PizzaBuilder("large").crust("thin").cheese().add("corn").add("paneer").build()
print(p)
print(PizzaBuilder("small").build())
try:
    PizzaBuilder("huge").build()
except ValueError as e:
    print(e)
```

Output:

```text
large thin-crust pizza, cheese=True, corn, paneer
small regular-crust pizza, cheese=False, no toppings
bad size: huge
```

## 4. The Pythonic way: keyword arguments and a dataclass
Python has **keyword and default arguments**, so for a simple object you often don't need a builder: every argument is named and optional.

```python
from dataclasses import dataclass, field

@dataclass(frozen=True)                  # frozen = immutable after creation
class Pizza:
    size: str
    crust: str = "regular"
    cheese: bool = False
    toppings: tuple = field(default=())

p = Pizza("large", crust="thin", cheese=True, toppings=("corn", "paneer"))
print(p)
print(Pizza("small"))
```

Output:

```text
Pizza(size='large', crust='thin', cheese=True, toppings=('corn', 'paneer'))
Pizza(size='small', crust='regular', cheese=False, toppings=())
```

**Still use a real builder when:** the parts come in **one at a time** (in a loop, from user choices), the order of steps matters, or you must check the whole object before creating it. For example, a SQL query:

```python
class Query:
    def __init__(self, table):
        self.table, self.cols, self.conds, self.order, self.n = table, ["*"], [], None, None
    def select(self, *cols):
        self.cols = list(cols); return self
    def where(self, cond):
        self.conds.append(cond); return self
    def order_by(self, col):
        self.order = col; return self
    def limit(self, n):
        self.n = n; return self
    def build(self):
        sql = f"SELECT {', '.join(self.cols)} FROM {self.table}"
        if self.conds:
            sql += " WHERE " + " AND ".join(self.conds)
        if self.order:
            sql += f" ORDER BY {self.order}"
        if self.n is not None:
            sql += f" LIMIT {self.n}"
        return sql

q = Query("students").select("name", "age")
for cond in ["age > 18", "course = 'CSE'"]:     # parts added one by one
    q.where(cond)
print(q.order_by("name").limit(5).build())
```

Output:

```text
SELECT name, age FROM students WHERE age > 18 AND course = 'CSE' ORDER BY name LIMIT 5
```

## 5. When to use it

| Pros | Cons |
|---|---|
| Readable creation of complex objects | An extra class |
| Can validate everything once in `build()` | Overkill for 2–3 fields in Python (use keyword arguments) |
| Builds immutable objects step by step | |

**In Python itself:** `str.join` over a list of parts (the string builder idea), `argparse.ArgumentParser` (`add_argument` many times, then `parse_args()`), SQLAlchemy's `select(...).where(...).order_by(...)`.

## 6. Interview questions
1. **What problem does Builder solve?** Telescoping constructors and objects with many optional parts.
2. **How is method chaining done?** Each setter returns `self`.
3. **Do you need Builder in Python?** Less often: keyword arguments with defaults and `@dataclass` cover most cases. Use it when parts are added step by step or need checking together.
4. **Builder vs Factory?** Factory picks **which** class in one call; Builder assembles **one** object in many calls.

## 7. Try yourself
1. Write a `ResumeBuilder` with `name()`, `add_skill()`, `add_project()` and `build()` that returns a formatted string.
2. Add a `director` function `margherita()` that uses the builder to make a fixed pizza.
