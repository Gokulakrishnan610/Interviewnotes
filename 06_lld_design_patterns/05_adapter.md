# 05 – Adapter Pattern

**Family:** Structural · **Practice:** [NeetCode – Adapter](https://neetcode.io/problems/adapter/question)

## Real-world scenarios (read this first)

> **In short:** use an Adapter when you must use a class whose methods **don't match** the interface your code already uses, and you **can't or shouldn't change** either side.

### Where you will use it
1. **Third-party payment, SMS or maps APIs.** Your app speaks `PaymentProcessor.pay(rupees)`. Stripe wants `charge(paise, currency)`, PayPal wants `sendMoney(String)`. One adapter per vendor; checkout code never changes.
2. **Switching vendors.** The company moves from Twilio to another SMS provider. You write a new adapter; the rest of the app doesn't notice.
3. **Legacy (old) code.** A 10-year-old billing module returns XML through `getBillXml()`. The new system expects `Invoice getInvoice()`. An adapter converts XML to `Invoice` so the old module can stay untouched.
4. **Different data formats.** A weather service returns Fahrenheit, your app works in Celsius. A sensor gives readings in a different unit or order. The adapter converts.
5. **Mobile and UI.** In Android, a `RecyclerView.Adapter` turns your `List<Student>` into rows the list view understands.
6. **Testing.** Wrap an external service in an adapter, then use a fake adapter in tests so tests don't call the real API.

### Signs you need it
- "This library does what we need, but its method names, units or parameters are different."
- You are about to change many files just to call a new library.

### Don't use it when
- You own both classes and can simply change one of them to match.

## 1. The problem
Your app has a `PaymentProcessor` interface and all your code uses it:

```java
interface PaymentProcessor {
    void pay(double amountInRupees);
}
```

Now you must use a third-party library (you **can't edit** it) whose method looks different:

```java
class StripeApi {
    void makeCharge(long amountInPaise, String currency) { ... }
}
```

Different method name, different units, extra parameter. You don't want to change your whole app, and you can't change the library.

## 2. The idea
> **Adapter:** a class in the middle that **implements the interface your code expects** and, inside, **calls the class that doesn't match**, converting the call.

**Real life:** a travel plug adapter. Your Indian charger doesn't fit a UK socket. The adapter has an Indian socket on one side and a UK plug on the other. Neither the charger nor the wall changes.

## 3. Class diagram

```mermaid
classDiagram
    class PaymentProcessor {
        <<interface>>
        +pay(double rupees)
    }
    class UpiPayment {
        +pay(double rupees)
    }
    class StripeAdapter {
        -StripeApi stripe
        +pay(double rupees)
    }
    class StripeApi {
        +makeCharge(long paise, String currency)
    }
    class Checkout {
        -PaymentProcessor processor
        +placeOrder(double total)
    }
    PaymentProcessor <|.. UpiPayment
    PaymentProcessor <|.. StripeAdapter
    StripeAdapter o-- StripeApi : adaptee
    Checkout --> PaymentProcessor : target
```

The **roles**:
- **Target** (`PaymentProcessor`): the interface your code (the **client**, `Checkout`) wants.
- **Adaptee** (`StripeApi`): the existing class with the wrong interface.
- **Adapter** (`StripeAdapter`): implements the target, holds an adaptee, translates.

## 4. Code

```java
interface PaymentProcessor {
    void pay(double rupees);
}

class UpiPayment implements PaymentProcessor {        // already matches
    public void pay(double rupees) {
        System.out.println("UPI: paid Rs." + rupees);
    }
}

// Third-party class: we CAN'T change it
class StripeApi {
    void makeCharge(long paise, String currency) {
        System.out.println("Stripe: charged " + paise + " " + currency + " (paise)");
    }
}

// The adapter
class StripeAdapter implements PaymentProcessor {
    private final StripeApi stripe;

    StripeAdapter(StripeApi stripe) { this.stripe = stripe; }

    public void pay(double rupees) {
        long paise = Math.round(rupees * 100);       // convert the units
        stripe.makeCharge(paise, "INR");             // call the other method
    }
}

class Checkout {
    private final PaymentProcessor processor;
    Checkout(PaymentProcessor processor) { this.processor = processor; }

    void placeOrder(double total) {
        System.out.println("Order total Rs." + total);
        processor.pay(total);                        // Checkout knows nothing about Stripe
    }
}

public class AdapterDemo {
    public static void main(String[] args) {
        new Checkout(new UpiPayment()).placeOrder(250.0);
        new Checkout(new StripeAdapter(new StripeApi())).placeOrder(99.5);
    }
}
```

Output:

```text
Order total Rs.250.0
UPI: paid Rs.250.0
Order total Rs.99.5
Stripe: charged 9950 INR (paise)
```

## 5. Flow

```mermaid
sequenceDiagram
    participant Checkout
    participant StripeAdapter
    participant StripeApi
    Checkout->>StripeAdapter: pay(99.5)
    StripeAdapter->>StripeAdapter: 99.5 rupees → 9950 paise
    StripeAdapter->>StripeApi: makeCharge(9950, "INR")
```

## 6. Object adapter vs class adapter

| | Object adapter (above) | Class adapter |
|---|---|---|
| How | **Has** the adaptee as a field (composition) | **Extends** the adaptee and implements the target |
| Java | `class A implements Target { Adaptee x; }` | `class A extends Adaptee implements Target` |
| Works with subclasses of the adaptee | Yes | No |
| Preferred? | **Yes** (composition over inheritance) | Only if you must override adaptee methods |

## 7. When to use it
- You want to use an existing or third-party class, but its interface doesn't match yours.
- Joining old (legacy) code to a new system.
- Making several different libraries look the same to your code.

| Pros | Cons |
|---|---|
| No change to the client or the library | One more class |
| Swapping the library later touches only the adapter | Many adapters can hide a messy design |
| Single Responsibility: conversion is in one place | |

**In Java itself:** `Arrays.asList()` (array → `List`), `InputStreamReader` (byte stream → character `Reader`), `Collections.enumeration()`.

## 8. Interview questions
1. **Adapter vs Facade?** Adapter makes **one** class fit an **existing** interface. Facade makes a **new, simpler** interface for **many** classes.
2. **Adapter vs Decorator?** Adapter **changes** the interface. Decorator keeps the **same** interface and adds behaviour.
3. **Which SOLID principles?** Open/Closed (add an adapter, don't edit the client) and Single Responsibility.
4. **Give a Java example.** `InputStreamReader` adapts an `InputStream` (bytes) to a `Reader` (characters).

## 9. Try yourself
1. Add a `PaypalApi` with `sendMoney(String amountText)` (for example `"99.50"`) and write a `PaypalAdapter`.
2. You have `class Celsius { double read(); }` and your app expects `interface FahrenheitSensor { double getF(); }`. Write the adapter.
3. Write a class adapter version of `StripeAdapter` and compare the two.
