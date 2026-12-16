# 03 – Builder Pattern

**Family:** Creational · **Practice:** [NeetCode – Builder](https://neetcode.io/problems/builder/question)

## Real-world scenarios (read this first)

> **In short:** use a Builder when an object has **many fields, most optional**, and you want it created in **one readable step** and **never half-filled** afterwards.

### Where you will use it
1. **Food order customisation (Domino's, Subway).** Size is required; crust, cheese, sauce and up to 10 toppings are optional. A builder lets the app add choices as the user taps, then `build()` checks the rules ("max 5 toppings") once.
2. **HTTP requests.** URL is required; method, headers, timeout, body are optional. Java's own `HttpRequest.newBuilder().uri(...).header(...).POST(...).build()` is a builder.
3. **User registration / profile.** Name and email are required; phone, address, date of birth, referral code are optional. The builder validates everything (email has `@`, age > 13) before the `User` exists.
4. **Reports and emails.** An email has to, cc, bcc, subject, body, attachments, priority. `new Email.Builder("to@x.com").subject("Hi").attach(file).build()` reads like English.
5. **SQL or search query builders.** `Query.from("students").where("age > 18").orderBy("name").limit(10)` builds the final SQL string step by step. Hibernate's `CriteriaBuilder` works like this.
6. **Test data.** In unit tests you need an `Order` with only one field changed. `anOrder().withStatus(PAID).build()` keeps tests short.

### Signs you need it
- A constructor has 4+ parameters, or several of the same type next to each other (`true, false, true`).
- You keep adding new constructors for new combinations.
- The object should be immutable, but there are too many fields for one constructor call.

### Don't use it when
- The class has 2 or 3 required fields. A normal constructor is clearer.

## 1. The problem
A class with many fields, most of them optional:

```java
new Pizza("large", "thin", true, false, true, false, "extra");
```

- What does the 4th `false` mean? Nobody knows without opening the class.
- Two `boolean`s next to each other are easy to swap by mistake.
- To allow "any combination" you need many constructors. This is called the **telescoping constructor** problem:

```java
Pizza(String size)
Pizza(String size, String crust)
Pizza(String size, String crust, boolean cheese)
Pizza(String size, String crust, boolean cheese, boolean olives) ...
```

Setters fix the readability, but then the object can be **half built** and can't be **immutable**.

## 2. The idea
> **Builder:** separate the **building** of a complex object from the object itself. You set the parts **one step at a time** with named methods, then call `build()` to get the finished, immutable object.

**Real life:** at a sandwich counter you say "bread: wheat, add cheese, add tomato, no onion", then "done". You get one finished sandwich.

## 3. Class diagram

```mermaid
classDiagram
    class Pizza {
        -String size
        -String crust
        -boolean cheese
        -List~String~ toppings
        -Pizza(Builder b)
        +toString() String
    }
    class Builder {
        -String size
        -String crust
        -boolean cheese
        -List~String~ toppings
        +Builder(String size)
        +crust(String c) Builder
        +cheese(boolean c) Builder
        +addTopping(String t) Builder
        +build() Pizza
    }
    Pizza -- Builder : nested inside
    Builder ..> Pizza : builds
```

Every setter-like method returns `this` (the builder), so you can **chain** the calls.

## 4. Code

```java
import java.util.ArrayList;
import java.util.List;

class Pizza {
    private final String size;          // required
    private final String crust;         // optional
    private final boolean cheese;       // optional
    private final List<String> toppings;

    private Pizza(Builder b) {          // only the Builder can call this
        this.size = b.size;
        this.crust = b.crust;
        this.cheese = b.cheese;
        this.toppings = List.copyOf(b.toppings);   // immutable copy
    }

    @Override
    public String toString() {
        return size + " pizza, " + crust + " crust, cheese=" + cheese + ", toppings=" + toppings;
    }

    static class Builder {
        private final String size;
        private String crust = "regular";   // defaults
        private boolean cheese = true;
        private final List<String> toppings = new ArrayList<>();

        Builder(String size) {               // required fields go in the constructor
            this.size = size;
        }

        Builder crust(String crust) { this.crust = crust; return this; }
        Builder cheese(boolean cheese) { this.cheese = cheese; return this; }
        Builder addTopping(String t) { toppings.add(t); return this; }

        Pizza build() {
            if (toppings.size() > 5) {       // check everything once, at the end
                throw new IllegalStateException("Max 5 toppings");
            }
            return new Pizza(this);
        }
    }
}

public class BuilderDemo {
    public static void main(String[] args) {
        Pizza p1 = new Pizza.Builder("Large")
                .crust("thin")
                .addTopping("olives")
                .addTopping("corn")
                .build();

        Pizza p2 = new Pizza.Builder("Small")
                .cheese(false)
                .build();

        System.out.println(p1);
        System.out.println(p2);

        try {
            Pizza.Builder b = new Pizza.Builder("Medium");
            for (int i = 0; i < 6; i++) b.addTopping("t" + i);
            b.build();
        } catch (IllegalStateException e) {
            System.out.println("Error: " + e.getMessage());
        }
    }
}
```

Output:

```text
Large pizza, thin crust, cheese=true, toppings=[olives, corn]
Small pizza, regular crust, cheese=false, toppings=[]
Error: Max 5 toppings
```

## 5. Flow

```mermaid
flowchart LR
    A["new Builder(Large)"] --> B[".crust(thin)"] --> C[".addTopping(olives)"] --> D[".build()"] --> E[(Pizza<br/>immutable)]
```

## 6. Constructor vs setters vs builder

| | Constructor | Setters | Builder |
|---|---|---|---|
| Readable with many fields | No | Yes | Yes |
| Object can be immutable | Yes | No | Yes |
| Can be half built | No | Yes | No (only after `build()`) |
| Check all fields together | Yes | Hard | Yes, in `build()` |

## 7. When to use it
- 4 or more fields, many of them optional.
- You want an **immutable** object.
- The object needs **validation** across several fields before it exists.

| Pros | Cons |
|---|---|
| Very readable calls | More code (fields written twice) |
| Immutable result | Overkill for 2–3 fields |
| Validation in one place | |

**In Java itself:** `StringBuilder`, `Stream.builder()`, `HttpRequest.newBuilder()`, `Locale.Builder`. In projects: Lombok's `@Builder`.

## 8. Interview questions
1. **Why is the `Pizza` constructor private?** So the only way to create a `Pizza` is through the builder, which validates it.
2. **Why do the builder methods return `this`?** To allow method chaining: `.crust(...).cheese(...)`.
3. **Builder vs Factory?** Factory decides **which class** to create, in one call. Builder decides **how** to assemble **one** complex object, in many steps.
4. **Where do required fields go?** In the builder's constructor, so you can't forget them.
5. **`StringBuilder` is a builder, why?** You add parts step by step with `append()` and get the final `String` with `toString()`.

## 9. Try yourself
1. Write a `User` class with a builder: `name` and `email` required; `age`, `phone`, `address` optional. `build()` must throw if `email` has no `@`.
2. Write a `HttpRequest` builder with `url`, `method` (default `GET`), `addHeader(key, value)` and `body`.
3. Make an SQL query builder: `new Query.Builder("students").where("age > 18").orderBy("name").limit(10).build()` returns the SQL string.
